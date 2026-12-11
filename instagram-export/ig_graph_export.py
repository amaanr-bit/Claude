#!/usr/bin/env python3
"""Export your own Instagram account's data through the official Instagram API.

Works for Business and Creator accounts ("Instagram API with Instagram Login",
graph.instagram.com). No Facebook Page needed.

Pulls:
  - profile.json        account info + follower / following / media counts
  - media.csv / .json   every post, reel and carousel with likes, comments and
                        per-post insights (reach, views, saves, shares, ...)
  - comments.csv        comments on your posts (with --comments)
  - account_insights.csv daily account metrics for the last N days (with --account-days)

Usage:
  export IG_ACCESS_TOKEN=...          # see README.md for how to get one
  python ig_graph_export.py --out ./ig_data --comments --account-days 30
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

API_VERSION = os.environ.get("IG_API_VERSION", "v24.0")
BASE = f"https://graph.instagram.com/{API_VERSION}"

PROFILE_FIELDS = "user_id,username,name,account_type,biography,website,profile_picture_url,followers_count,follows_count,media_count"
MEDIA_FIELDS = "id,caption,media_type,media_product_type,permalink,media_url,thumbnail_url,timestamp,like_count,comments_count,is_comment_enabled"
COMMENT_FIELDS = "id,text,username,timestamp,like_count"

# Metrics we try per post. Not every metric exists for every media type, so
# unsupported ones are dropped automatically (see media_insights()).
MEDIA_METRICS = ["reach", "views", "saved", "shares", "total_interactions", "likes", "comments", "follows", "profile_visits", "ig_reels_avg_watch_time", "ig_reels_video_view_total_time"]
ACCOUNT_METRICS = ["reach", "follower_count"]


class IGClient:
    def __init__(self, token: str, pause: float = 0.2):
        self.token = token
        self.pause = pause
        self.s = requests.Session()

    def get(self, path_or_url: str, **params) -> dict:
        url = path_or_url if path_or_url.startswith("http") else f"{BASE}/{path_or_url.lstrip('/')}"
        if "access_token=" not in url:
            params["access_token"] = self.token
        for attempt in range(5):
            r = self.s.get(url, params=params, timeout=30)
            if r.status_code == 200:
                time.sleep(self.pause)
                return r.json()
            err = _error(r)
            # 4 / 17 / 32 / 613 = rate limiting; 1 / 2 = transient
            if err.get("code") in (1, 2, 4, 17, 32, 613) or r.status_code >= 500:
                wait = 2 ** attempt * 5
                print(f"  rate-limited/transient error ({err.get('message')}), retrying in {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            raise IGError(r.status_code, err)
        raise IGError(r.status_code, _error(r))

    def paginate(self, path: str, **params):
        data = self.get(path, **params)
        while True:
            yield from data.get("data", [])
            nxt = data.get("paging", {}).get("next")
            if not nxt:
                return
            data = self.get(nxt)


class IGError(Exception):
    def __init__(self, status: int, err: dict):
        self.status, self.err = status, err
        super().__init__(f"HTTP {status}: {err.get('message')} (code {err.get('code')})")


def _error(r: requests.Response) -> dict:
    try:
        return r.json().get("error", {})
    except ValueError:
        return {"message": r.text[:200]}


def media_insights(c: IGClient, media_id: str, metrics: list[str]) -> dict:
    """Fetch insights, dropping metrics the API rejects for this media type."""
    def parse(resp):
        out = {}
        for m in resp.get("data", []):
            vals = m.get("values") or [{}]
            out[m["name"]] = m.get("total_value", {}).get("value", vals[0].get("value"))
        return out

    try:
        return parse(c.get(f"{media_id}/insights", metric=",".join(metrics)))
    except IGError:
        pass
    out = {}
    for m in metrics:  # fall back to one metric at a time
        try:
            out.update(parse(c.get(f"{media_id}/insights", metric=m)))
        except IGError:
            continue
    return out


def write_csv(path: Path, rows: list[dict]):
    if not rows:
        return
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="ig_data", help="output folder (default: ig_data)")
    ap.add_argument("--limit", type=int, default=0, help="only the N most recent posts (0 = all)")
    ap.add_argument("--no-insights", action="store_true", help="skip per-post insights (faster)")
    ap.add_argument("--comments", action="store_true", help="also export comments on each post")
    ap.add_argument("--account-days", type=int, default=0, help="export daily account insights for the last N days (max 30)")
    args = ap.parse_args()

    token = os.environ.get("IG_ACCESS_TOKEN")
    if not token:
        sys.exit("Set IG_ACCESS_TOKEN first (see README.md).")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    c = IGClient(token)

    profile = c.get("me", fields=PROFILE_FIELDS)
    (out / "profile.json").write_text(json.dumps(profile, indent=2, ensure_ascii=False))
    print(f"@{profile.get('username')}: {profile.get('followers_count')} followers, {profile.get('media_count')} posts")

    media, comments = [], []
    for i, m in enumerate(c.paginate("me/media", fields=MEDIA_FIELDS, limit=50), 1):
        if args.limit and i > args.limit:
            break
        if not args.no_insights:
            m.update({f"insight_{k}": v for k, v in media_insights(c, m["id"], MEDIA_METRICS).items()})
        if args.comments and m.get("comments_count"):
            for cm in c.paginate(f"{m['id']}/comments", fields=COMMENT_FIELDS, limit=50):
                comments.append({"media_id": m["id"], "permalink": m.get("permalink"), **cm})
        media.append(m)
        print(f"  [{i}] {m.get('timestamp', '')[:10]} {m.get('media_type')} likes={m.get('like_count')} comments={m.get('comments_count')}")

    (out / "media.json").write_text(json.dumps(media, indent=2, ensure_ascii=False))
    write_csv(out / "media.csv", media)
    if args.comments:
        write_csv(out / "comments.csv", comments)

    if args.account_days:
        days = min(args.account_days, 30)
        until = datetime.now(timezone.utc)
        since = until - timedelta(days=days)
        rows: dict[str, dict] = {}
        for metric in ACCOUNT_METRICS:
            try:
                resp = c.get("me/insights", metric=metric, period="day", since=int(since.timestamp()), until=int(until.timestamp()))
            except IGError as e:
                print(f"  account metric {metric} unavailable: {e}", file=sys.stderr)
                continue
            for series in resp.get("data", []):
                for v in series.get("values", []):
                    day = v.get("end_time", "")[:10]
                    rows.setdefault(day, {"date": day})[metric] = v.get("value")
        write_csv(out / "account_insights.csv", sorted(rows.values(), key=lambda r: r["date"]))

    print(f"\nDone: {len(media)} posts, {len(comments)} comments -> {out.resolve()}")


if __name__ == "__main__":
    try:
        main()
    except IGError as e:
        sys.exit(f"Instagram API error: {e}")
