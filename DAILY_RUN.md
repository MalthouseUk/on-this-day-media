# On This Day – daily run instructions

These instructions are for the nightly scheduled task that prepares the next day's five posts
for the "On This Day" Facebook Page (owner: Simon, UK, Europe/London time).

## The five posts (always in this order)
1. **Born on this day**: multi-photo post (cover + one page per person, 4:5 portrait 1080x1350). 6 people.
2. **We remember** (died on this day): multi-photo post. 4 people.
3. **Events in history**: Facebook Reel (9:16 video), 3–4 events.
4. **Top of the charts**: Facebook Reel, UK and US Number 1 for 3 different years.
5. **Sport on this day**: Facebook Reel, 3–4 moments.

## Content rules
- Audience is mostly older readers in the UK, **and Simon also wants to reach an American audience**.
  UK English spelling, warm and slightly witty "quality newspaper" tone.
- Mix of eras and fields, with a strong lean towards the 1950s–80s (TV, film, music, sport people grew up with).
- **Lead with British.** In every list, put the best-known British person/event first (TV stars,
  comedians, *Only Fools*-era actors, England sport, British boxers and so on).
- **Always include America too.** Every post should also have at least one name or event that
  Americans would know well (Hollywood stars, Motown, Elvis, Apollo, Muhammad Ali…). Pick
  subjects famous on both sides of the Atlantic where possible.
- **Avoid sport that only one country follows**, e.g. NHL ice hockey, NFL records, baseball stats,
  or county cricket. Use US sport only when it is world-famous (Ali, Jesse Owens, a landmark Super Bowl).

## Caption format (changed 30 Nov 2026)
Captions are in `data/YYYY-MM-DD.json` → `captions`. Keep the **first line exactly as before**
(e.g. `🎂 Born on this day – 30 November`), because the weekly report sorts posts by that emoji.
Then:
1. **An easy question straight after the title**, before the list, so people see it without tapping
   "See more". Make it specific and nostalgic, tied to the featured item, e.g. "Who remembers
   Morecambe and Wise on Christmas Day?" or "Where were you when this was Number 1?"
2. **Feature one item:** a "⭐" line naming the day's standout person/event (usually the British
   lead), followed by 2–3 short sentences telling its story.
3. Then the rest as a short bulleted list under a heading like "Also born today:".
4. Close with the usual "Swipe through for their stories ➡️" on the picture posts. Do not repeat the
   question at the end.

Example:
```
🎂 Born on this day – 27 November

Who remembers Morecambe and Wise on Christmas Day? 📺

⭐ Ernie Wise (1925)
The "little one with the short, fat, hairy legs" was born in Bramley, Leeds. With Eric Morecambe he made the most-watched Christmas shows in British TV history.

Also born today:
• Jimi Hendrix (1942) – rewrote the rules of the electric guitar
• Bruce Lee (1940) – the legend who took kung fu worldwide
• Buster Merryfield (1920) – Uncle Albert in Only Fools and Horses
• Anders Celsius (1701) – the Swede who gave us degrees Celsius
• Lashana Lynch (1987) – from Hammersmith to the world of 007

Swipe through for their stories ➡️
```
- For the Charts post the question still goes at the top; feature one song with a line about it,
  then list the UK and US Number 1s as before.
- The closing question on the videos (`questions` in the JSON) stays as it is.
- Choose well-known, family-friendly subjects. Avoid violent deaths, suicides, disasters and
  atrocities as headline items. Keep any political figure strictly neutral and factual.
- Never include photos of real people, logos, copyrighted song lyrics or music.
- Do not repeat the chart years used on the previous few days if avoidable. Rotate decades.
- **Every fact must be checked with a web search before use**: birth and death dates, chart
  number ones (use officialcharts.com for UK and Wikipedia "List of Billboard Hot 100 number ones
  of YEAR" for US, matching the chart week that contains the date), and sport/history dates.
- For living people, check their **current** role/club/status (things change: e.g. a manager
  moving clubs). Never describe a living person as dead or vice versa.
- Bios: exactly 3 short paragraphs (about 20–30 words each). The first paragraph must start with
  a letter (not a quote mark) because it gets a drop cap.
- `short` is a one-line description (max ~50 characters) for the cover page.
- `born`/`died` dates in the form "26 November 1922"; use "c. 1797" if only approximate;
  `died` is null for living people.

## Build
```
pip install --break-system-packages pillow numpy   # only if missing; ffmpeg must be present
python3 tools/build_day.py YYYY-MM-DD
```
This reads `data/YYYY-MM-DD.json` (copy the shape of `data/2026-11-26.json`) and writes the
folder `YYYY-MM-DD/`. After building, look at the cover images and at least two person pages
(and check the build printed no "OVERFLOW" lines; if it did, shorten that bio and rebuild).

Commit `data/YYYY-MM-DD.json` and `YYYY-MM-DD/` to `main` and push.
Public media URL pattern:
`https://raw.githubusercontent.com/MalthouseUk/on-this-day-media/main/YYYY-MM-DD/<file>`

## Scheduling in Buffer
- Organization: "My organization" (id 6b07edec87c54196b3239129)
- Facebook Page channel "On This Day" (id 6b07ef248541f09ecbaca020)
- Read the channel's posting schedule with get_channel and use that day's five time slots, in
  order, for the five posts (born, remembered, history, charts, sport). Use mode
  `customScheduled` with `dueAt` in Europe/London time, `schedulingType` automatic,
  `metadata.facebook.type` = "post" for posts 1–2 and "reel" for posts 3–5. Skip any slot already in the past.
- Images: one asset per picture, in file-name order, each with short alt text.
- Posts 3–5 are **Reels**: use the `*_reel.mp4` file (9:16) as the single video asset and set
  `metadata.facebook.type` = "reel". (The square `*_NNnov.mp4` files are kept as a spare.)
- Caption text: the matching section of `captions.txt`, then a blank line and **1–2 hashtags**:
  always `#OnThisDay`, plus at most one topical tag in CamelCase (e.g. `#MusicHistory`,
  `#FootballHistory`, `#BornOnThisDay`). Never more than 2 on Facebook.
- Before creating posts, list the posts already scheduled for that date and do not duplicate.
- Buffer's free plan holds max 10 scheduled posts at once.

## Finish
Send Simon one short summary: the date, the names/events/chart songs in each post, the times
scheduled, and anything uncertain. Remind him he can edit or delete any post in Buffer before
it goes out.

## Film clips
`clips/history.mp4`, `clips/charts.mp4`, `clips/sport.mp4` and `clips/outro.mp4` are AI film
clips made once in Higgsfield. The build adds them automatically (film opening + closing shot on
each video). Do not edit or regenerate them.

## Instagram (same posts, same times)
- Channel "onthisdayprofile" (Instagram Business, id 6b097b928541f09ecbc107a7).
- Schedule the same five posts on Instagram at the same five times as Facebook (Instagram has no
  posting schedule of its own in Buffer; always use `customScheduled` with the Facebook slot times).
- Posts 1–2: carousel. `metadata.instagram` = {"type": "post", "shouldShareToFeed": true}; use the
  `.jpg` versions of the pages (not `.png`), in file-name order. Instagram allows max 10 images.
- Posts 3–5: Reels. `metadata.instagram` = {"type": "reel", "shouldShareToFeed": true}; video asset
  is the same `*_reel.mp4` file.
- Caption: the same caption as Facebook (without its hashtags), then a blank line and **3–5
  hashtags**: always `#OnThisDay`, plus 2–4 that genuinely fit that post, in CamelCase
  (e.g. `#70sMusic #UKCharts` for charts, `#FootballHistory` for sport, `#BornOnThisDay` or a
  famous person's name for birthdays). No generic filler tags; never more than 5.
- Buffer's free plan holds max 10 scheduled posts across BOTH channels. Before creating, count the
  posts still scheduled; if 5 + 5 would exceed 10, schedule Facebook first and report which
  Instagram posts could not be scheduled.
- Check every created Instagram post has status scheduled and no error.
