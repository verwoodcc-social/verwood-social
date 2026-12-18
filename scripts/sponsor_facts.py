"""One-off, read-only: totals for the sponsor dashboard. Prints counts only (no names or captions).

  python scripts/sponsor_facts.py --since 2026-06-01 --until 2026-12-18 --year 2026
"""
import argparse
import json
import os
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kit import config as C, posts as P, report as RP  # noqa: E402
from kit.debuts import players_in, parse_date  # noqa: E402
from kit.meta import Meta, Insights, MetaError  # noqa: E402
from kit.playcricket import PlayCricket, PlayCricketError  # noqa: E402
from kit.review import GitHub  # noqa: E402
from kit.run import published_issues  # noqa: E402


def audience(ins):
    out, m = {}, ins.m
    for key, metric, extra in (("ig_followers", "follower_demographics", {}),
                               ("ig_engaged", "engaged_audience_demographics", {"timeframe": "this_month"}),
                               ("ig_reached", "reached_audience_demographics", {"timeframe": "this_month"})):
        for bd in ("city", "country", "age", "gender"):
            try:
                d = ins._get(f"{m.ig_id}/insights", metric=metric, period="lifetime", metric_type="total_value",
                             breakdown=bd, **extra).get("data", [])
                res = (((d[0].get("total_value") or {}).get("breakdowns") or [{}])[0].get("results") or []) if d else []
                out.setdefault(key, {})[bd] = sorted(((r["dimension_values"][0], r["value"]) for r in res),
                                                     key=lambda x: -x[1])[:25]
            except (MetaError, IndexError, KeyError) as e:
                out.setdefault(key, {})[bd] = f"not available: {e}"
    for metric in ("page_follows_city", "page_fans_city", "page_fans_gender_age", "page_fans_country"):
        try:
            d = ins._get(f"{m.page_id}/insights", metric=metric, period="lifetime").get("data", [])
            v = (d[0].get("values") or [{}])[-1].get("value") if d else None
            out[f"fb_{metric}"] = sorted(v.items(), key=lambda x: -x[1])[:25] if isinstance(v, dict) else v
        except MetaError as e:
            out[f"fb_{metric}"] = f"not available: {e}"
    return out


def kit_posts(cfg, ins, gh, since, until):
    issues = published_issues(gh, since)
    months, views, matched, total_feed = {}, 0, 0, 0
    cap = RP.kit_captions(issues)
    ms, (y, mth) = [], (since.year, since.month)
    while (y, mth) <= (until.year, until.month):
        ms.append((y, mth))
        y, mth = (y + 1, 1) if mth == 12 else (y, mth + 1)
    for y, mth in ms:
        a, b = RP.month_bounds((y, mth), cfg.tz)
        k = RP.kit_posts(issues, a, b)
        months[f"{y}-{mth:02d}"] = {"items": k["items"], "feed": k["feed"], "stories": k["stories"], "rows": k["rows"]}
        for p in ins.page_posts(a, b) + ins.ig_posts(a, b):
            if RP._key_text(p.get("text") or "") in cap:
                matched += 1
                views += int(p.get("views") or 0)
    by_kind = Counter()
    for v in months.values():
        for name, n in v["rows"]:
            by_kind[name] += n
    return {"months": {k: {x: v[x] for x in ("items", "feed", "stories")} for k, v in months.items()},
            "by_kind": by_kind.most_common(), "feed_posts_matched": matched, "views_of_kit_feed_posts": views}


def club(cfg, pc, year):
    side_of = P.Side(cfg)
    seen, teams, home, played, junior_ids, adult_ids = set(), Counter(), 0, 0, set(), set()
    women_ids, problems = set(), []
    for season in (year, year + 1):
        try:
            matches = pc.season_results(season)
        except PlayCricketError as e:
            problems.append(f"season {season}: {e}")
            continue
        for m in matches:
            d = parse_date(m.get("match_date"))
            mid = str(m.get("id"))
            side = side_of.of(m)
            if not d or d.year != year or not side or mid in seen:
                continue
            if m.get("home_club_id") == m.get("away_club_id"):
                continue  # club v club
            seen.add(mid)
            team = (m.get(f"{side}_team_name") or "").strip()
            res = str(m.get("result") or "").upper()
            if res in ("C", "A", "CON", "M") or "cancel" in str(m.get("result_description") or "").lower():
                continue
            played += 1
            teams[team] += 1
            home += side == "home"
            try:
                det = pc.match_detail(mid)
            except PlayCricketError as e:
                problems.append(f"match {mid}: {e}")
                continue
            ids = {pid for pid, _ in players_in(cfg, det)}
            if cfg.is_junior(team):
                junior_ids |= ids
            else:
                adult_ids |= ids
            if "women" in team.lower() or "ladies" in team.lower() or "girls" in team.lower():
                women_ids |= ids
            time.sleep(0.3)
    return {"year": year, "matches_played": played, "home_matches": home, "teams_that_played": len(teams),
            "matches_by_team": teams.most_common(), "players": len(junior_ids | adult_ids),
            "adult_players": len(adult_ids), "junior_players": len(junior_ids),
            "womens_and_girls_players": len(women_ids), "problems": problems}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="2026-06-01")
    ap.add_argument("--until", default=None)
    ap.add_argument("--year", type=int, default=2026)
    a = ap.parse_args()
    cfg = C.load(C.ROOT / "club.yml")
    since = datetime.fromisoformat(a.since).replace(tzinfo=timezone.utc)
    until = datetime.fromisoformat(a.until).replace(tzinfo=timezone.utc) if a.until else datetime.now(timezone.utc)
    ins = Insights(Meta(os.environ.get("META_TOKEN"), cfg["facebook"].get("page_id")))
    out = {"audience": audience(ins)}
    out["kit"] = kit_posts(cfg, ins, GitHub(), since, until)
    out["club"] = club(cfg, PlayCricket(os.environ.get("PLAYCRICKET_API_TOKEN"), cfg.site_id), a.year)
    out["meta_problems"] = list(dict.fromkeys(ins.problems))
    print("SPONSOR_FACTS " + json.dumps(out))


if __name__ == "__main__":
    main()
