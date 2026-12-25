# What's new

## 1.39.0 (25 December 2026)

- A Christmas post goes out on 25 December every year at 10:00, automatically: "Merry Christmas from Verwood CC" with a thank-you message and a grid of up to 5 photos from the photo store, one per team folder where possible, newest first (club.yml → christmas). Actions → Make posts → "christmas" makes it by hand. 2026's was posted by hand, so the first automatic one is 25 December 2027.

## 1.38.0 (25 December 2026)

- Club news can show several photos: a grid of up to 6 under the headline instead of one photo behind it. Attach several photos to the form, or name photos already in the SharePoint store, one per line (e.g. Indoor B/Indoor B 1.jpeg).
- Fix: a club news preview made before 10:00 was held like a feed post and never opened. Previews are now opened straight away; only automatic posts wait for 10:00.

## 1.37.0 (17 December 2026)

- Results with a photo from the game: the whole photo at the top, then top batting and bowling (two each) and the score, so the photo isn't covered. Adult teams only; junior teams keep no names on the graphic. This is now the club's setting (photo_results → style: lead) instead of the darkened background.

## 1.36.1 (17 December 2026)

- Fix: a new player whose surname and first initial matched someone in the CricketStatz history (e.g. Alison Richmond and Adam Richmond, "Richmond A") was taken as having played before, so got no debut post. A CricketStatz name already linked to a Play-Cricket player (careers/links.csv) now only counts for that player.

## 1.36.0 (17 December 2026)

- Match photos behind a graphic (results, debuts, milestones) and photo-led results now show the whole photo, not a zoomed-in crop: a blurred copy of it fills the space around it.
- Mums & daughters games no longer count as someone's first game for the club (club.yml → debuts → exclude_teams), so a player's first proper game gets its debut post.
- Actions → Throwback archive has a "Rebuild the debut history from scratch" option (needed after changing debuts → exclude_teams). The old history is only replaced once every season has been read.
- Actions → Make posts → "debuts" checks yesterday's games again, including ones already posted, for a debut that was missed, and posts it.

## 1.35.0 (17 December 2026)

- Results with a photo from the game now keep the usual graphic (score, top batting and bowling) with the photo darkened behind it, like the debut posts, instead of the photo being the whole post (club.yml → photo_results → style: background; use lead for the old look). Junior teams keep the photo-led look, which shows no names on the graphic. "From the game" follow-up posts are unchanged.

## 1.34.0 (14 December 2026)

- The kit can be started on time from outside GitHub: an issue titled "Run posts…" (opened by the club's own account, e.g. from a Power Automate scheduled flow) starts a full Make posts run, and "Run evening Stories…" starts Evening Stories. The issue is closed when the run finishes. GitHub's own schedule stays as a backup; nothing is posted twice.

## 1.33.0 (6 December 2026)

- Saving to GitHub (the posted list, post images and other saved state) is retried up to 5 times if GitHub refuses it.
- Safety net against double posts: before posting, the kit checks its own post records from the last 3 weeks; anything that already has one is skipped (and added back to the posted list). To post something again on purpose, close its old record as "Not planned" and remove its key from state/posted.json.

## 1.32.3 (5 December 2026)

- Fix: a conceded match was shown as a neutral "Conceded". The kit now checks who conceded (Play-Cricket's result description, or else who the result is given to): the opposition conceding is a win ("Won: opposition conceded"), Verwood conceding a loss ("Lost: conceded"). Actions → Match info shows how any match's result is recorded.

## 1.32.2 (2 December 2026)

- GitHub started the scheduled runs hours early on 2 December, so the held 10:00 posts never went out and the 18:00 Stories were skipped. The midday and afternoon Make posts runs are now full runs (anything still held goes out, as well as game-off checks), and Evening Stories has two later tries (19:31 and 21:31 UTC). Nothing is ever posted twice.

## 1.32.1 (26 November 2026)

- Throwback Thursday captions include a link to the full scorecard on the club's Play-Cricket site (club.yml → throwback → scorecard_link).

## 1.32.0 (23 November 2026)

- Same-day results grouped: when 3 or more results from one day go out together they're one carousel post: a summary slide (like the round-up), then each game's card. Up to 8 games per post (a busier day is split). Captain's reports go in the caption, cut to two sentences. Milestones and debuts stay separate. Re-shared as an evening Story like single results. Set in club.yml → group_results.

## 1.31.3 (21 November 2026)

- Instagram Stories that fail with "Media ID is not available" are now retried, like "does not exist".

## 1.31.2 (19 November 2026)

- Fix: Throwback Thursday was made at 06:17 but then skipped by the later runs that post at 10:00. Later runs now make the same game again until it has gone out.

## 1.31.1 (15 November 2026)

- Instagram archive removed (the saved photos were deleted from SharePoint at the club's request).

## 1.31.0 (15 November 2026)

- Instagram archive (Actions → Instagram archive): saves the photos from the club's own Instagram posts (not the kit's graphics; a video's cover image) to SharePoint → Social media photos → Instagram archive → <month>, named by date and caption, keeping their Instagram date, with head-and-shoulders crops of each clear face in a Crops folder (face detection only, no recognition). The photo sync leaves the archive out. Safe to rerun.

## 1.30.0 (15 November 2026)

- Debuts: a post when someone plays their first adult game for the club (club debut), or a youth player who has only played junior cricket for us plays their first adult game (adult debut, "From our juniors"). Junior debuts aren't posted. Who has played before is learnt from every scorecard since 2016 plus the CricketStatz history (state/debuts.json: ids and dates only), built with the Throwback archive job; no debut posts until that's complete. Set in club.yml → debuts.

## 1.29.0 (13 November 2026)

- Photo-led results: when a photo from the game is in the team's own folder (added on the day of the game or up to 3 days after), the result goes out as that photo, full size, with the score in a banner. A photo that arrives after the result has gone out gets a "From the game" post instead, once per game. No player names on the graphic; for junior teams none in the caption either. The photo sync now keeps the date each photo was added to SharePoint. Set in club.yml → photo_results.

## 1.28.2 (13 November 2026)

- Player of the Week and Month: only games played May to August (the outdoor league season) count. Monthly awards for May to August, on 1 June to 1 September.

## 1.28.1 (13 November 2026)

- Player of the Week: one weekly win per player per month (a week counts in the month its Sunday falls in); the next best player wins instead. Player of the Month can go to anyone. Club-v-club games are left out. Actions → Awards review shows a past season's winners without posting.

## 1.28.0 (13 November 2026)

- Player of the Week (Tuesdays, for Monday to Sunday) and Player of the Month (the 1st, for last month), April to September games, every team including juniors. Points from the scorecards: 1 a run (+15 for 50, +30 for 100), 20 a wicket (5 in pairs-style junior cricket, +20 for five in an innings), 10 a catch or stumping, +5 a win; at least 50 points to win. Adult winners' photos are used when in the photo store; a junior's never. Set in club.yml → awards.

## 1.27.1 (13 November 2026)

- Result graphics no longer show the Victory / Defeat word: the line saying who won is shown larger instead, above the scores. club.yml → show → result_word: true brings the word back.

## 1.27.0 (12 November 2026)

- Countdown to the new season: a post (and Story) 7, 6, 5, 4, 3, 2 and 1 weeks, 3 days and 1 day before the first outdoor senior game, read from the Play-Cricket fixtures. March and April only; a club photo behind it when there is one. Set in club.yml → countdown.

## 1.26.0 (12 November 2026)

- Monthly report email: a committee-only section ranking every post of the month on Facebook and Instagram (the kit's and any posted by hand) by views and interactions, with averages by type and kit versus by hand. The sponsor PDF is unchanged. Actions → Top posts shows the same for any month without sending anything.

## 1.25.1 (12 November 2026)

- Throwback Thursday now starts with the oldest standout games and works forward, so recent seasons come last. It still skips a team used in the last three weeks where it can.

## 1.25.0 (12 November 2026)

- Evening Stories: the day's match result and Throwback Thursday Stories go out again on Instagram at 18:00 UK time, when Instagram is busiest. Each once. Set in club.yml → evening_stories.

## 1.24.0 (12 November 2026)

- Feed posts go out at 10:00 UK time (club.yml → posts → post_from), when Facebook is busiest; they're still made early. Stories-only posts (Today, Game off) and runs started by hand go straight away. Make posts now runs at 06:17, 08:17, 09:01 and 10:01 UTC. Captain's reports are waited for until 09:55.

## 1.23.0 (12 November 2026)

- Throwback Thursday: each Thursday from November to March, a standout game from a past season (a century, five-wicket haul, big or very close win, tie or big total), any team, each game once. Actions → Throwback archive finds the games (Wednesday nights, and by hand). Set in club.yml → throwback.

## 1.22.0 (12 November 2026)

- Game off: a Story when Play-Cricket shows a game as cancelled or abandoned (yesterday, today or tomorrow), once per game. Checked on every Make posts run, plus new checks at 11:47, 13:47 and 16:17 UTC. Set in club.yml → game_off.

## 1.21.0 (12 November 2026)

- Word copies of the kit's documents: Markdown saved in SharePoint → Social media kit documents → Markdown is turned into Word documents in Social media kit documents (Actions → Word documents, daily at 05:11 UTC and on demand). Set in club.yml → word_docs.

## 1.20.0 (Verwood)

- Photos emailed to Media@verwoodcc.co.uk: the committee gets a morning email listing new photos waiting
  in To check (each photo is mentioned once).
- iPhone HEIC photos are converted to JPEG when the photo store is copied in.
- The monthly report email (not the sponsor PDF) ends with photo counts per team and the teams with none.

## 1.19.0 (Verwood)

- Photo store moved to the club SharePoint (Club Documents → Documents → Social media photos), so photos can
  be added from a phone or computer without a GitHub account (club.yml → photo_store).
- A folder for every current team, named exactly as on Play-Cricket. Check setup makes a folder for any
  team added to the list. Team names match whether Play-Cricket writes "Under 12" or "U12".

## 1.18.0 (Verwood)

- Weekly backup: every Sunday the kit and the private photo store are saved to the club SharePoint
  (club.yml → backup; setup in docs/BACKUP-SETUP.md). The newest 8 weeks are kept.
- Make posts: a "date" box to catch up a missed day.
- Instagram Stories are retried when Instagram says the image isn't ready yet.

## 1.17.0 (Verwood)

- Expiry reminders: every morning the kit checks when the Meta token, the player photos key and the
  Microsoft 365 email secret run out, and emails the committee 30 and 7 days before (club.yml →
  expiry_reminders). The reminder closes itself with a "renewed" email once the new key is saved.
  Check setup shows each expiry date.

## 1.16.0 (Verwood)
- **Captain's match reports:** a Microsoft Form + Power Automate flow (docs/CAPTAINS-REPORT-SETUP.md)
  sends a captain's few lines and player of the match to the kit, which adds them to that game's result
  post. Adult results wait until 9:15am for a report (a third morning run at about 9:20 makes sure they
  go out); a report arriving earlier posts its result within minutes. Settings under `captain_reports:`.

## 1.15.0 (Verwood)
- **Season fixture lists:** 1–7 April, one post per team (senior and youth) with all its outdoor summer
  fixtures (date, opponent, time, home/away), spread across the week so a few go out each morning:
  seniors first, then the juniors from oldest down. Settings under `season_fixtures:`.

## 1.14.0 (Verwood)
- **Season review:** first Monday of October, one carousel for the outdoor season: every adult team's
  record and league position, a slide per team (record, league finish, top 3 run scorers, wicket
  takers and catchers), the career milestones reached that season, and the all-time career leaders.
  Replaces October's monthly leaderboards. Settings under `season_review:`.

## 1.13.0 (Verwood)
- **League tables:** on the last day of each month, April to September, one carousel with the league
  table for each adult team (from Play-Cricket), Verwood's row highlighted, and a caption listing each
  team's position. Cups, junior and indoor leagues are left out; a team only appears once it has played.
  Settings under `league_tables:`. The setup check previews last season's final tables.

## 1.12.0 (Verwood)
- **Milestone watch:** with Friday's fixtures, a post (and Story) listing players close to a career
  milestone whose team plays that week, e.g. "Charlie Gajic needs 20 runs for 10,000 career runs".
  Players count if they've played for that team in the last 3 weeks. Settings under
  `career_milestones → watch`.
- Career milestones always use full names; a junior's photo is never shown with their name.
- `careers/links.csv` can add two CricketStatz records together for one player (`#1+#2`).

## 1.11.0 (Verwood)
- **Career milestones:** a post when a player reaches 500 career runs (then every 500), or 50 wickets,
  appearances, catches or catches as wicketkeeper (then every 50). Saturday, midweek and Sunday sides
  start from the CricketStatz totals to the end of 2026 (`careers/baseline.csv`) and add each outdoor
  Play-Cricket game from 2027. Women's Softball uses Play-Cricket only (all past outdoor seasons are
  added up once). Players are matched by Play-Cricket id (`careers/links.csv`); a few shared names need
  checking by hand. Indoor, junior and winter games aren't counted.
- Saved totals and the leaderboards cache now hold shortened names only.

## 1.10.0 (Verwood)
- **Problem alerts by email:** if the daily posts, a post, a club news preview or the sponsor report
  fails, a *problem* issue opens and the committee is emailed (through Microsoft 365, to ALERT_EMAIL_TO
  or REPORT_EMAIL_TO). Repeats don't send more emails. When it works again the issue closes itself and a
  short "fixed" email goes out. The daily posts only email if both morning runs fail, so a brief
  Play-Cricket blip doesn't cause an alert.

## 1.9.0 (Verwood)
- **Season leaderboards:** first Monday of each month, May to October, one carousel post: a club-wide
  board for all adult teams, then one per adult team (3+ games). Top 5 run scorers (innings, highest
  score), wicket takers (best figures) and catches & stumpings, season to date. Junior and indoor
  teams are left out. Scorecards are read once and cached. Settings under `leaderboards:`.
- The setup check previews the leaderboards from the latest outdoor season's real scorecards.
- Sponsor report email: subject set in club.yml (`report → email_subject`).

## 1.8.0 (Verwood)
- **Monthly sponsor report:** on the 1st of each month, a one-page PDF for the sponsor with last month's
  views, accounts reached, likes/comments/shares, followers (and change), the top three posts and how
  many posts and Stories carried their logo. Opened as an issue (label *report*) to forward on; never
  posted. Run it for any month from **Actions → Sponsor report**. Needs the Meta token to include
  `read_insights` and `instagram_manage_insights`; the setup check says if it doesn't.

## 1.7.0 (Verwood)
- **Club news and events:** Issues → New issue → *Club news or event*. Fill in a headline, details and
  (optionally) a date, time, venue, link, photo and a "post on" date. The kit makes a branded post and
  Story and opens it for approval. News is always previewed first, even with automatic posting.
- Approved news with a "post on" date waits (label *scheduled*) and goes out with that morning's run.
- Events get a "Today" reminder Story on the morning of the event.
- Only people with access to the repository can use the form; anyone else's is ignored.

## 1.6.0 (Verwood)
- **Match photos as backgrounds:** match result, milestone and results summary posts use a photo from
  the private photo store's `match-photos` folders, darkened under the club blue. Each team has its own
  folder; `Indoor`, `Juniors` and `Club` cover everything else. Photos rotate (least recently used
  first), so they don't need to be from the game itself. Milestones with a player photo keep that
  instead. Without any photos, posts look as before. Settings under `match_photos:`.

## 1.5.0 (Verwood)
- **Matchday stories:** each morning there's a games day, one "Matchday" story goes to Instagram and
  Facebook Stories listing that day's senior games, home and away, with kick-off time, opponent and
  venue. No feed post. Home games with no ground on Play-Cricket show Potterne Park (indoor games
  don't get a guessed venue). Settings under `matchday:`.
- Daughters and Sons teams now count as junior teams.

## 1.4.0 (Verwood)
- **Milestone posts:** 50s, 100s and five-wicket hauls get a post (and story) of their own, made
  alongside the daily match post. Never repeated.
- **Player photos** (optional) from a private photo store: `adults/` and `juniors/` folders. Adults
  get photo and name; juniors follow ECB guidance and never get both (`milestones → junior_photos`).
  Photos are only ever drawn into the finished graphic and are never saved in this repository.

## 1.3.0 (Verwood)
- **Instagram and Facebook Stories:** each post can also go out as a tall 1080×1920 story, after the
  normal post (`posts → stories`). Busy weeks split across several story frames. A story that fails
  never affects the normal post, and a retry only re-does what didn't go out.

## 1.2.0
- **Shortened names for every team by default** (`juniors → apply_to_all_teams: true`). Juniors
  often play in adult, women's and family sides, so a team's name doesn't tell you a player's
  age. Every player is now shown as first name and initial ("Ben T."), or whatever
  `juniors → names` says. Set `apply_to_all_teams: false` to show full names for adult teams again.

## 1.1.1
- Copes with Play-Cricket briefly blocking requests: the kit waits and retries for a few minutes,
  only blames the API token when Play-Cricket really says it's wrong, and runs a second time
  each morning in case the first try couldn't get through. Nothing is ever posted twice.
- *Workflow change:* `make-posts.yml` has a second morning run. Copy it across if *Update kit* asks you to.

## 1.1.0
- **Your own pictures:** a background photo for all graphics or one per post type, with your club
  colour laid over it so text stays readable (`background_darkness`).
- **Sponsor:** a logo or name at the bottom of every graphic, and optionally in captions.
- **Your own wording:** post titles, "Victory"/"Defeat" and the other result words, and the
  fixtures sign-off.
- **Show or hide:** top performers, the toss line, grounds on fixtures, and your handle and website.
- **Own designs:** files in `my-templates/` replace the kit's (see `docs/OWN-DESIGNS.md`).
- **Update kit button:** get new versions from the Actions tab without losing your settings.
- Setup check lists the pictures and changes you're using, and warns about photos that would look blurry.

All new settings are optional. Existing `club.yml` files work unchanged.

## 1.0.0
- First release: fixtures, results round-up and match result posts from Play-Cricket, with
  approval through GitHub issues and posting to Facebook and Instagram.
