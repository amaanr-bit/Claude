# Instagram self-export

Two scripts that pull **your own** Instagram data into CSV/JSON. Pick by account type:

| Account type | Script | How it works | Risk to account |
|---|---|---|---|
| Business / Creator | `ig_graph_export.py` | Official Instagram API | None, it's sanctioned |
| Personal | `ig_session_export.py` | Your logged-in session via Instaloader | Low if used occasionally; automated access is against Instagram's Terms |

Switching a personal account to a **Creator** account is free and takes about 30 seconds
(Settings → Account type and tools → Switch to professional account). It unlocks the
official API and real insights (reach, views, saves, shares), which the session
script can't see. Recommended.

```bash
pip install requests instaloader
```

---

## Option A: Official API (`ig_graph_export.py`)

### Get an access token (one-time, ~15 min)
1. Go to <https://developers.facebook.com/apps> → **Create app** → use case **"Manage messaging & content on Instagram"** (type: Business).
2. In the app: **Instagram → API setup with Instagram login**.
3. Under **Generate access tokens**, click **Add account** and log in with your Instagram account.
   Grant `instagram_business_basic` and `instagram_business_manage_insights`.
4. Click **Generate token** and copy it. It's valid ~60 days. Refresh it with:
   ```bash
   curl "https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=$IG_ACCESS_TOKEN"
   ```

The app can stay in Development mode; you don't need App Review to read your own account.

### Run
```bash
export IG_ACCESS_TOKEN='paste-token-here'     # don't commit it
python ig_graph_export.py --out ig_data --comments --account-days 30
```

Flags: `--limit N` (recent N posts), `--no-insights` (faster), `--comments`, `--account-days N` (≤30).

Output in `ig_data/`:
- `profile.json`
- `media.csv` / `media.json`: one row per post, with `insight_reach`, `insight_views`, `insight_saved`, `insight_shares`, …
- `comments.csv`
- `account_insights.csv`: daily reach and follower count

---

## Option B: Personal account (`ig_session_export.py`)

**Run this on your own computer**, not a server: logins from cloud IPs get challenged.

```bash
# Log in to instagram.com in Firefox, then import that session:
instaloader --load-cookies firefox
# (or: instaloader --login YOUR_USERNAME, which handles 2FA)

python ig_session_export.py YOUR_USERNAME --out ig_data
python ig_session_export.py YOUR_USERNAME --out ig_data --people          # + followers/following
python ig_session_export.py YOUR_USERNAME --out ig_data --download-media  # + photos/videos
```

Output: `profile.json`, `posts.csv` (likes, comments, video views, caption, hashtags), and optionally `followers.csv` / `following.csv` and media files.

Be gentle: run it occasionally, not on a schedule every hour. If you see a
"Please wait a few minutes" or checkpoint error, stop and retry later.

---

## Then analyze

Upload the CSVs to Claude and use the `performance-analyzer-sms`,
`content-pattern-analyzer-sms` or `audience-growth-tracker-sms` skills.
