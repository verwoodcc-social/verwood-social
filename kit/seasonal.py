"""Seasonal greetings: a Christmas post on 25 December every year, with a grid of photos from the store.

club.yml → christmas. It goes out with the morning posts (10:00), automatically, once a year.
"""
from datetime import date

from .matchphotos import MatchPhotos

DEFAULT_CAPTION = (
    "🎄 Merry Christmas from everyone at {club}!\n\n"
    "To all our players, volunteers, parents and followers: thank you for everything you've given the club this "
    "year. From summer league days to winter indoor nights, and from our youngest juniors to our senior sides, "
    "none of it happens without you.\n\n"
    "We hope you have a wonderful Christmas and a happy, healthy New Year. See you in {next_year}! 🏏")


def due(cfg, today):
    c = cfg["christmas"]
    return bool(c.get("enabled")) and today.strftime("%m-%d") == str(c.get("date") or "12-25")


def pick_photos(photos, n, year):
    """Up to n photos, one per team folder where possible (newest first), so the grid shows a mix of teams.
    Photos in the To check folder never reach the store, so only photos the team has approved are used."""
    groups = []
    for name, files in photos.folders.values():
        fs = sorted(files, key=lambda f: (f.stat().st_mtime, f.name), reverse=True)
        groups.append(fs)
    groups.sort(key=lambda fs: fs[0].stat().st_mtime, reverse=True)
    out, round_ = [], 0
    while len(out) < n and any(len(g) > round_ for g in groups):
        for g in groups:
            if len(g) > round_ and len(out) < n:
                out.append(g[round_])
        round_ += 1
    return out


def christmas_post(cfg, photos_root, today):
    from .news import _tags
    c = cfg["christmas"]
    club, short = cfg["club"]["name"], cfg.short_name
    fmt = {"club": club, "short_name": short, "year": today.year, "next_year": today.year + 1}
    headline = str(c.get("headline") or "Merry Christmas from {short_name}").format(**fmt)
    strap = str(c.get("strap") or "").format(**fmt)
    caption = str(c.get("caption") or DEFAULT_CAPTION).format(**fmt).strip()
    chosen = pick_photos(MatchPhotos(photos_root), max(0, min(int(c.get("photos") or 5), 6)), today.year)
    data = {"kind": "news", "kicker": str(c.get("kicker") or "Season's greetings"), "headline": headline,
            "when": "", "venue": "", "link": "", "blurb": strap,
            "collage": [str(f) for f in chosen] if len(chosen) > 1 else [],
            "bg_photo": str(chosen[0]) if len(chosen) == 1 else ""}
    return {"key": f"christmas-{today.year}", "kind": "news", "title": f"Merry Christmas {today.year}",
            "data": data, "caption": caption + _tags(cfg),
            "alt": f"{club}: {headline}. {strap}".strip()}
