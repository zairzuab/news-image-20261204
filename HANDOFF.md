# Final handoff — build complete, not submitted

Repository: /home/hatch/workspace/makefun/news-image-20261204-hermes
Bounty: https://make.fun/bounty/news-image-20261204
Entry deadline: 2026-12-06T00:00:00Z (Sunday 6 December, 07:00 WIB).
Result due: 2026-12-20T08:00:00Z.

## Image for the parent to inspect

Full resolution: /home/hatch/.hermes/cache/scratch/news1204-verification/a/entry.png
Independent second run: /home/hatch/.hermes/cache/scratch/news1204-verification/b/entry.png
300-pixel preview: /home/hatch/.hermes/cache/scratch/news1204-verification/thumbnail-300.png
These scratch paths are outside the counted repository. The program regenerates the image; no pre-rendered PNG is needed in the repository. Scratch files may expire, so regenerate if necessary.

SHA256: 1c37601bcffda722f9f7c5020e731275baf6b12db83e682a33ec1ed9765a3592
PNG bytes: 180627, below 1048576.
Dimensions: 1024 by 1024; RGB, eight bits per channel.

## Design and visual-review checklist

A cream-paper newspaper with navy masthead THE WORLD / IN ONE DAY, a prominent 4 DECEMBER 2026 / FRIDAY date box, red and teal hierarchy and 30 numbered dispatches.

Top-left dominant lead: SAROV FIRE: FIVE DEAD, explicitly REPORTED TODAY and “Thursday fire”. It says officials report normal radiation and an unclear cause. The illustration is a dark industrial building with a small contained orange/red flame and a Russia locator marked Sarov. It is not a reactor explosion, mushroom cloud or radiation disaster.
Top-right: Papua's cumulative 62-dead toll attributed to the police, with a small Indonesia silhouette; below it, KIM RETURNS HOME with a Friday train-arrival caption and a compact train drawing.
Middle: three large cards for India's rate increase, Woolworths' breached 14m-record database and Mercosur's Montevideo summit. India, Australia and Uruguay silhouettes sit below the body text, alongside a +0.50 percentage-point display, lock and trade-container illustrations. The Uruguay silhouette locates Montevideo, not the entire Mercosur bloc.
Bottom: 24 compact briefs, four columns by six rows. Briefs are 17-pixel headlines with smaller explanatory lines; the six major stories carry thumbnail hierarchy. The briefs will not all be comfortably readable at 300 px. Parent must decide whether that trade-off is acceptable.

No visual API review was attempted, per the opening instruction that vision is blocked. Geometry checks do not establish aesthetic quality, recognisable silhouettes or actual thumbnail readability. Please inspect full resolution and the 300-pixel preview before publishing.

## Stories and dates

All entries below are dated 4 December 2026 as events, disclosures, releases or explicitly qualified same-day reports. NEWS_RESEARCH.md was written directly through this session's write/edit calls, never script-assembled. It holds one numbered record per printed story, URLs, date traps and limitations.

01. Sarov: five deaths disclosed 4 Dec after Thursday 3 Dec industrial fire; radiation normal according to officials.
02. Papua: police report cumulative 62-dead toll on 4 Dec; unrest began earlier.
03. Kim Jong Un returns home by train early 4 Dec after China visit; Xi talks were earlier in the week.
04. India: RBI raises repo rate by 50 basis points to 6% on 4 Dec.
05. Australia: Woolworths discloses breach on 4 Dec of a database containing about 14 million records; impact still being assessed.
06. South America: Mercosur leaders gather in Montevideo on 4 Dec amid trade-strategy disputes.
07. Sweden: Kristersson sets out new government's growth priorities in 4 Dec parliamentary declaration.
08. Japan: overseas same-sex marriage recognition ruling first reported 4 Dec; judgment was Tuesday 1 Dec.
09. Japan: 4 Dec sources report a proposed five-year 70 trillion yen defence plan; not approved spending.
10. Senegal: 4 Dec Reuters exclusive reports TikTok removal response to police migrant-boat-content complaint.
11. India: officials report 25 Odisha deaths linked to suspected fake liquor on 4 Dec; cause under investigation.
12. Philippines: Sara Duterte testifies at impeachment trial on 4 Dec; allegations are not convictions.
13. Philippines: November inflation of 7.4% released on 4 Dec, down from 7.8%.
14. OECD: raises global growth outlook on 4 Dec; 3.2% for 2026 is a forecast.
15. Asia: Friday 4 Dec stocks reverse early gains amid AI concerns; not an asserted closing result.
16. Global currencies: dollar reaches a 21-month high in 4 Dec trading.
17. Energy: oil extends losses in later 4 Dec market report as US inventories weigh.
18. Malaysia: AirAsia announces carbon surcharge on 4 Dec, effective 15 January 2027.
19. Australia: Sydney-area fire bans and summer heatwave on 4 Dec; no forecast maximum mislabelled as measured.
20. China: PBOC deputy governor argues against a surplus-focused trade debate on 4 Dec.
21. Europe/Ukraine: France proposes discussion of sanctions on fuel supplies into Russia on 4 Dec; not enacted curbs.
22. Europe: France summons Russian diplomat and Britain disputes alleged call transcript on 4 Dec; transcript not treated as authentic.
23. South Korea: 4 Dec statement/report on seeking UNESCO taekwondo recognition, not recognition granted.
24. Vanuatu: 4 Dec report of planned deep-sea assessment; not completed science findings.
25. Pacific: 4 Dec report of WCPFC consideration of proposed fishing-vessel waste/gear rules; not adopted rules.
26. South Africa: SPAR reports annual comparable headline EPS down 50.1% on 4 Dec; not revenue down 50%.
27. Canada: National Bank releases quarterly earnings on 4 Dec; adjusted net C$1.319bn rounds to printed C$1.32bn.
28. US/Taiwan: 4 Dec report of TSMC Phoenix groundbreaking scheduled later that day; image explicitly says due/planned, not completed.
29. US: Nasdaq futures down over 2% in 4 Dec trading, before jobs data; not cash-market closing losses.
30. South Korea: FIFA/AFC inspection activities begin 4 Dec, confirmed by dated SBS report and Chosun coverage.

Rejected: Epstein House vote (1 Dec), Senate passage (2 Dec), fresh Kim-Xi summit framing, WMO record El Nino warning (3 Dec), Germany missile announcement (3 Dec), Rubio NATO remarks already in a 3 Dec Reuters dateline, and a ScienceDaily story citing a 2025 paper without proof of first reporting today.

Research limitation: the ledger relies on dated search-index evidence. Multiple full-page paths failed through proxy/tunnel errors, publisher blocking or HTTP 401/403. Searches cross-checked major leads with independent outlets and primary announcements where available, but no full-page reading is claimed. US futures and Asia stocks share an AI-related driver; the selection is politics/economy-heavy despite climate, science, culture and sport briefs. The day was still in progress during research; this is not a certified end-of-day comprehensive edition.

## Executed verification

- Verified the kit manifest's 11 listed files against their declared byte sizes and SHA256 digests.
- Queried the live requirements route: entry_fee was null; deadline and result-due values matched the brief. No fee paid.
- Executed main.py twice under Python 3.14.9 with -I -S (no site packages), from a separate working directory, with only main.py and type-atlas.bin copied into a read-only source directory.
- Applied a 512 MiB address-space limit and 59-second CPU limit to each subprocess, plus a 60-second wall timeout. Runs completed in 0.740 and 0.700 seconds.
- Changed timezone and hash seed between runs; outputs were byte-identical, with the SHA256 above.
- Independent stdlib PNG parser verified signature, exact IHDR values, IHDR/IDAT/IEND structure, every chunk CRC, end-of-file position, zlib EOF, decompressed length and all 1024 filter-0 scanlines.
- Independently opened and verified the PNG with build-only Pillow, then generated the 300-pixel preview. The generator itself imports only math, os, pathlib, struct and zlib.
- Runtime layout audit passed: text bounds remain on canvas; no overlapping text boxes; selected locator/train exclusion rectangles do not overlap text. Earlier audit failures prompted real layout fixes.
- Numbered ledger records and generator story IDs are exactly 01–30, with no duplicate numbers.
- Verified owner JSON, SPDX first line/blank second line and three README image badges. Badge URLs were authored exactly as requested, including reward and the rank leaderboard link.
- Every text deliverable was authored in this session and edited in a later assistant message. main.py underwent several substantive revisions, including parser correction, geometry repairs, cautious breach wording, antialiased glyph resampling and runtime audits. The binary glyph atlas was generated in-session from permitted local fonts, then recompressed in a later call. Build-only __pycache__ was removed.

## Not verified / parent responsibilities

- Python 3.13 is not installed here; local Python is 3.14.9. Docker is also absent. The exact grader interpreter/container, one-CPU scheduling and network-disabled sandbox were not executed. The source uses ordinary Python 3.13-compatible stdlib APIs and performs no networking, but that is not an exact-container test.
- No make.fun bundle/check/transcript gate, grade-local judge, paid judge call, GitHub publication, commit, About edit, signature or submission was performed. The parent owns bundling and submission. Do not claim these checks passed based on local PNG validation.
- Preserve the genuine recorded session unchanged and include the relevant parent chat(s), instructions/skills and run metadata required by the kit. Do not recreate transcripts or invent provider/version information.
- Parent should set repository homepage to https://make.fun/bounty/news-image-20261204 and topics makefun, ai-agents, bounties, growth. Owner file already names the requested wallet. No private key or credential is shipped.
- Run the parent's transcript and repository checks before submitting. The README's make.fun footer uses the campaign URL without inventing an unknown referral code.

## Score expectation

No judge score was obtained. I do not have evidence to expect the approximately 988,500 paid-place bar. A cautious expectation is below that bar: this preserves the requested approximately-30-story hierarchy but retains very small briefs and several related market stories. The earlier 3 December scores in the brief are context, not measurements or a guarantee for this image. No win or paid rank is claimed.
