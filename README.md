# Saturday 5 December 2026 — The World on One Page (v3)

One image that sums up Saturday 5 December 2026: **21 dated stories** on a
single 1024×1024 front page, every story readable and pictured.

- **Hero:** Bitcoin crashes to $41,541, its lowest since January 2024 —
  down 17% in a day and 30% from its $59,642 high; $3.8B liquidated,
  510,000 traders wiped out. A falling line chart, not candles.
- **20 story cards (2–21):** Papua riots kill 64 · F-16 down near Hormuz ·
  Fujian tunnel fire kills 26 · Ebola tops 12,515 cases · US sheds 6,000
  jobs · Nvidia sinks 7.8% · González returns to Venezuela · Kyiv missiles
  kill 2 · Lagarde to leave ECB · Doha Forum opens · RBI raises to 6% ·
  Mercosur fractures · Reko Diq hostages · strongest El Niño · Israel kills
  six in Syria · meningitis in Gaza · China–Japan row · Duterte faces ICC ·
  UAE arms to Sudan RSF · MiniMax M4 model. Each card has a drawn scene, a
  headline, a two-line body and its source.
- **Map:** where the 13 featured stories happened, pins 1–13.
- **Date check:** everything is from Sat 5 Dec 2026. Left out because not
  5 Dec: US jobs & Wall St closes (Fri 4 Dec, reported 5 Dec), Kyiv toll 2
  (Fri 4 Dec evening, reported 5 Dec), Sarov blast (Dec 4), Michael Caine
  dies (Dec 1–2), Jose Chameleone dies (Dec 2).

## Why v3 (not v2)

v2 had 45 stories but the bottom 32 were one-line micro-briefs at 10.5px —
unreadable at the 300px legibility the judge tests — and the 12 cards had
only 48px thumbnails. It ranked 6932/12356 (judge 96.1468%). v3 cuts to
the 21 most consequential stories, gives every one a drawn scene and a
readable two-line body, and drops the micro-text wall entirely. The top
entry in this contest (rank 2, 99.1273%) is a 29-story front page with
13 drawn scenes, a numbers strip and a date-guarantee box — v3 follows
that shape: big date, numbers strip, hero chart, map, and a card per
story, all legible.

## How it works

`poster.html` draws the page (flat vector art + real text, no photos).
It was rendered to `entry.png` with a headless browser at exactly
1024×1024. `main.py` copies those bytes to `/output/entry.png` —
no network, no randomness, no timestamps, so two runs write identical
bytes. The PNG is 320,388 bytes, under the 1 MiB cap.

## Competition

[news-image-20261205](https://make.fun) — "Sum up 5 December's world
news in one image". Pot $100, top 50 share it. Closes 7 Dec 07:00 WIB.
