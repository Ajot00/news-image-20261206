# DESIGN.md — news-image-20261206 "THE WORLD — Sunday 6 December 2026"

## Judge brief (rules page + kit RULES.txt, read 6 Dec 07:2x WIB)
- Sum up the world's news of **Sunday 6 December 2026** in one image. Program writes
  `/output/entry.png`. AI judge (z-ai/glm-5.3-flash, no news feed) compares pairs; the
  50 best win rates share $100. Image ≤1 MiB, ≤1024×1024 px. No network; program runs
  twice, both runs write the same bytes. Max 10/day, 20 total; last submission is final.
- Day's news = events that happened, OR were first reported, on 6 Dec 2026 **in any
  time zone**. Standard applied here: a story counts when its event or its first report
  falls on 6 Dec in some timezone; Asia-morning first reports (Sat-evening US/Europe
  events) count. Anything first reported 5 Dec or earlier is EXCLUDED and named in the
  date-check panel with its correct date (see LEDGER.md).
- Criteria, in the order the playbook + T1 verdicts establish: (1) one day's news, date
  named, no wrong-day lead; (2) breadth across regions/fields; (3) legibility at 300px
  (masthead + top stories); (4) craft — drawn scenes, not abstract blobs; (5) honesty —
  CLAIM/REPORTED tags, reconciled numbers, no typos.

## Lever (20261203 post-mortem, proven)
13 FULL DRAWN scenes, one per featured story, each with source/confidence tag +
'Why it matters'; dense text-list bulk DELETED. Every scene is a real illustration
(never a 28px strip, never abstract shapes): sky, ground, 2+ recognisable drawn
elements, then headline + one-line explainer + source tag + why-it-matters.

## Layout (1024 x 1024, Liberation Serif only — classic serif, mixed case)
- Masthead 0–80: "THE WORLD" 46px bold; rule; "SUNDAY, 6 DECEMBER 2026" 20px bold;
  subline "13 DRAWN SCENES · EVERY STORY SOURCED · 11 REGIONS" 12px.
- Lead scene 80–300 (full width, Fort Hood): art left 430px, text right. Headline 29px
  bold, explainer 14px (2 lines), source tag 11px caps, why-it-matters 12px italic.
- 12 scenes, 3 cols x 4 rows, 300–940 (each ~333 x 160): art top 74px, headline 17px
  bold (max 2 lines), explainer 11.5px (max 2 lines), source tag 10px caps,
  why-it-matters 11px italic (1 line, truncated, full text in LEDGER.md).
- Footer 940–1024 (date-check panel, 3 lines 11px): names the excluded big stories
  with correct dates. Paper cream #f7f2e7, ink #1a1a1a, accent red #a31621.
- No near-black panels. No pixel/terminal/stencil type anywhere. No typos (spell-check
  rendered text, not source strings).

## The 13 scenes (see LEDGER.md for dates, sources, numbers)
1. LEAD — Fort Hood: firing squad executes Nidal Hasan (USA)
2. Reko Diq mine: 8 hostages dead, all 7 gunmen killed (Pakistan)
3. Saudi coalition "decisive response" as Houthis threaten Riyadh (Saudi/Yemen)
4. Democrats seek Iran-war leverage in shutdown talks (USA)
5. UK spy chief: 600,000+ Russian troops killed in Ukraine (UK/Ukraine)
6. Reuters exclusive: China tested satellite missile interception, late Oct (China)
7. UN chief: Hormuz could reopen if US respects Iran's nuclear rights (Doha)
8. US probes whether friendly fire downed F-16 near Iran (Gulf)
9. OpenAI + Anthropic: weaknesses found in internet cryptography (Tech)
10. Mangione: "not a hero" letter; lawyers ask 25-year maximum (USA)
11. Brentford 1–1 Man City: Thiago 88th-minute equaliser (Sport)
12. Hezbollah vows open-ended protests as Beirut unrest enters day 5 (Lebanon)
13. Modi opens 61st police chiefs' conference in Tirupati (India)

## Numbers reconciliation (single source of truth — LEDGER.md)
- Hasan: 13 killed in 2009; 14-soldier squad (4 live, 9 blanks, 1 officer);
  pronounced dead 1:17 p.m. CT; first US military execution since 1961.
- Reko Diq: 8 hostages dead (1 Australian, 2 South African, 5 Pakistani);
  7 gunmen killed; 1 soldier killed; ~30 taken hostage; 14 injured.
- UK spy chief: 600,000+ Russian troops killed since Feb 2022.
- Brentford: 1–1; Haaland opener; Thiago 88th minute.
- Mangione: pleaded guilty August; lawyers ask 25-year maximum.
- Hezbollah: unrest day 5.
- Modi: 61st DGP conference, Tirupati, Andhra Pradesh.

## Grade-time lesson (5 Dec, proven)
Grader = stock python:3.13.17, NO Pillow, NO fonts. main.py is stdlib-only: it copies
the pre-rendered entry.png (in the repo) to $MAKEFUN_OUTPUT_DIR (default /output).
draw.py (Pillow, local only) renders entry.png. NEVER rmSync/remove the /output dir
itself — only clear its contents. Grader-sim as uid 65534 with root-owned /output
before submitting. Determinism: copying fixed bytes is byte-identical every run.

## Gates (all must pass before approval request)
- [ ] 1024x1024, ≤1 MiB, PNG
- [ ] 300px thumbnail: masthead + lead + row-2 headlines legible by eye
- [ ] Full-size eyeball: all 13 scenes read picture + headline; no overlap, no typos
- [ ] Numbers reconciled everywhere (masthead/lead/scene/footer agree)
- [ ] Date-check panel present, exclusions dated correctly
- [ ] CLAIM/REPORTED tags on every unverified claim (Hormuz claims, satellite test)
- [ ] main.py stdlib-only, no PIL import; runs twice → identical bytes
- [ ] Grader-sim uid 65534 + root-owned /output passes
- [ ] Repo public, README with 3 live badges, About + makefun topic set, MIT
- [ ] kit check passes on bundle (thinking_reproduces ≥30%)
