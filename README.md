# Saturday 5 December 2026 — The World on One Page

One image that sums up Saturday 5 December 2026: **45 dated stories** on a
single 1024×1024 front page.

- **Hero:** Bitcoin crashes to $41,541, its lowest since January 2024 —
  down 17% in a day and 30% from its $59,642 high; $3.8B liquidated,
  510,000 traders wiped out.
- **12 numbered cards:** Papua riots kill 64 · F-16 down near Hormuz ·
  Fujian tunnel fire kills 26 · Ebola tops 12,515 cases · US sheds 6,000
  jobs · Nvidia sinks 7.8% · González returns to Venezuela · Kyiv missiles
  kill 2 · Lagarde to leave ECB · Doha Forum opens · RBI raises to 6% ·
  Mercosur fractures.
- **32 more stories** (14–45) in three columns, each with its source.
- **Date check:** everything is from Sat 5 Dec 2026. Left out because not
  5 Dec: US jobs & Wall St closes (Fri 4 Dec, reported 5 Dec), Kyiv toll 2
  (Fri 4 Dec evening, reported 5 Dec), Sarov blast (Dec 4), Michael Caine
  dies (Dec 1–2), Jose Chameleone dies (Dec 2).

## How it works

`poster.html` draws the page (flat vector art + real text, no photos).
It was rendered to `entry.png` with a headless browser at exactly
1024×1024. `main.py` copies those bytes to `/output/entry.png` —
no network, no randomness, no timestamps, so two runs write identical
bytes. The PNG is under the 1 MiB cap.

## Competition

[news-image-20261205](https://make.fun) — "Sum up 5 December's world
news in one image". Pot $100, top 50 share it. Closes 7 Dec 07:00 WIB.
