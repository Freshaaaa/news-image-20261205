# NOTES — news-image-20261205

## v1 — first build (5 Dec 15:25 WIB)

45 stories, 1024×1024, 394,785 bytes, main.py twice byte-identical
(sha256 d067fed4). Hero: Bitcoin crash ($41,541, −17% in 24h).
12 cards + 32 briefs, all 10 regions covered.

Fixes during build: briefs overflowed the 1024px height on v1 (datecheck
+ legend clipped) — shortened all 32 briefs to ~1 line each and tightened
brief line-height (1.28→1.22) and datecheck/legend margins; card 13
region "MERCOSUR · S. AMERICA" wrapped to two lines — shortened to
"MERCOSUR". Final render verified: all 45 stories counted (1 hero +
12 cards + 32 briefs, numbered 14–45), regions line matches the cards,
stats strip matches the cards, map pins distinct, no typos, no overflow,
no clipping.

Research: 54 stories verified across all regions (subagent); 9 weakest
dropped to fit the 45-story layout (FIBA U15, Gagan Narang IOA, VSIP,
OECD Argentina, China Mobile chip training, Malibu sewage, Nigeria
Obasanjo, PNG Bougainville, SEC Freedom Holding — El Niño kept as a
global brief). Date caveats: Kyiv toll is 2 killed / 12 injured (not 25);
Papua toll is 64 (62 Papua + 2 Kendari); Sarov blast was Dec 4 (reported
Dec 5); Michael Caine (Dec 1–2) and Jose Chameleone (Dec 2) excluded as
not Dec 5.

NOT submitted yet — waiting for user's explicit submit yes.
