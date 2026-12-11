#!/usr/bin/env python3
"""Export your own Instagram profile using your logged-in session (Instaloader).

For PERSONAL accounts, where the official API isn't available. Run this on your
own computer, never on a server or cloud machine: a login from a datacenter IP
is a classic trigger for Instagram's security checks.

It only reads YOUR profile, waits between requests, and uses Instaloader's
built-in rate limiter. Instagram's Terms still disallow automated collection,
so keep runs occasional (e.g. once a week, not on a loop).

Pulls:
  - profile.json   bio, follower / following / post counts
  - posts.csv      every post: date, type, caption, likes, comments, video views, URL
  - followers.csv / following.csv   (with --people; this is the most "botty" part, use sparingly)
  - media files    (with --download-media)

Setup (once):
  pip install instaloader
  # Easiest: log in to instagram.com in Firefox, then:
  instaloader --load-cookies firefox
  # or log in interactively (handles 2FA):
  instaloader --login YOUR_USERNAME

Usage:
  python ig_session_export.py YOUR_USERNAME --out ./ig_data [--people] [--download-media]
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import time
from pathlib import Path

try:
    import instaloader
except ImportError:
    sys.exit("Install Instaloader first: pip install instaloader")


def nap(lo=2.0, hi=5.0):
    time.sleep(random.uniform(lo, hi))


def write_csv(path: Path, rows: list[dict]):
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("username", help="your own Instagram username (must match the saved session)")
    ap.add_argument("--out", default="ig_data")
    ap.add_argument("--limit", type=int, default=0, help="only the N most recent posts (0 = all)")
    ap.add_argument("--people", action="store_true", help="also export followers and following lists")
    ap.add_argument("--download-media", action="store_true", help="also download photos/videos")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    L = instaloader.Instaloader(
        dirname_pattern=str(out / "media"),
        download_videos=args.download_media,
        download_video_thumbnails=False,
        download_geotags=False,
        download_comments=False,
        save_metadata=False,
        compress_json=False,
        quiet=True,
    )
    try:
        L.load_session_from_file(args.username)
    except FileNotFoundError:
        sys.exit(f"No saved session for {args.username}. Run: instaloader --load-cookies firefox  (or --login {args.username})")

    who = L.test_login()
    if who != args.username:
        sys.exit(f"Session belongs to {who!r}, not {args.username!r}. This script only exports your own account.")

    profile = instaloader.Profile.from_username(L.context, args.username)
    info = {
        "username": profile.username,
        "full_name": profile.full_name,
        "biography": profile.biography,
        "external_url": profile.external_url,
        "followers": profile.followers,
        "following": profile.followees,
        "posts": profile.mediacount,
        "is_private": profile.is_private,
        "is_business": profile.is_business_account,
    }
    (out / "profile.json").write_text(json.dumps(info, indent=2, ensure_ascii=False))
    print(f"@{profile.username}: {profile.followers} followers, {profile.mediacount} posts")

    rows = []
    for i, p in enumerate(profile.get_posts(), 1):
        if args.limit and i > args.limit:
            break
        rows.append({
            "shortcode": p.shortcode,
            "url": f"https://www.instagram.com/p/{p.shortcode}/",
            "date_utc": p.date_utc.isoformat(),
            "type": p.typename,
            "is_video": p.is_video,
            "likes": p.likes,
            "comments": p.comments,
            "video_views": p.video_view_count if p.is_video else "",
            "caption": (p.caption or "").replace("\r", " "),
            "hashtags": " ".join(p.caption_hashtags),
            "mentions": " ".join(p.caption_mentions),
            "location": p.location.name if p.location else "",
        })
        if args.download_media:
            L.download_post(p, target=profile.username)
        print(f"  [{i}] {p.date_utc:%Y-%m-%d} {p.typename} likes={p.likes} comments={p.comments}")
        nap()
    write_csv(out / "posts.csv", rows)

    if args.people:
        for name, it in (("followers", profile.get_followers()), ("following", profile.get_followees())):
            people = []
            for n, u in enumerate(it, 1):
                people.append({"username": u.username, "full_name": u.full_name, "user_id": u.userid})
                if n % 50 == 0:
                    print(f"  {name}: {n}")
                    nap(5, 12)
            write_csv(out / f"{name}.csv", people)
            print(f"  {name}: {len(people)} total")
            nap(10, 20)

    print(f"\nDone: {len(rows)} posts -> {out.resolve()}")


if __name__ == "__main__":
    try:
        main()
    except instaloader.exceptions.ConnectionException as e:
        sys.exit(f"Instagram refused the request ({e}). Stop and try again in a few hours; don't hammer it.")
