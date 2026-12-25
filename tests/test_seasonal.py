from datetime import date

from kit import seasonal as S


def test_christmas_due_only_on_the_day(verwood):
    verwood["christmas"]["enabled"] = True
    assert S.due(verwood, date(2027, 12, 25)) and not S.due(verwood, date(2027, 12, 24))
    verwood["christmas"]["enabled"] = False
    assert not S.due(verwood, date(2027, 12, 25))


def test_christmas_post_grid_one_per_team(verwood, tmp_path):
    for team, n in (("1st XI", 3), ("Under 13", 2), ("Women's Softball", 1)):
        d = tmp_path / "match-photos" / team
        d.mkdir(parents=True)
        for i in range(n):
            (d / f"p{i}.jpg").write_bytes(b"x")
    verwood["christmas"].update(enabled=True, photos=4)
    p = S.christmas_post(verwood, tmp_path, date(2027, 12, 25))
    assert p["key"] == "christmas-2027" and p["kind"] == "news"
    teams = [c.split("match-photos/")[1].split("/")[0] for c in p["data"]["collage"]]
    assert len(teams) == 4 and len(set(teams[:3])) == 3          # a mix of teams before any repeats
    assert "See you in 2028!" in p["caption"] and "Verwood" in p["data"]["headline"]


def test_christmas_job(verwood):
    from kit.run import due_jobs
    verwood["christmas"]["enabled"] = True
    assert "christmas" in due_jobs(verwood, date(2027, 12, 25))
    assert "christmas" not in due_jobs(verwood, date(2027, 12, 26))
