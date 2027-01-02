# Monthly question checks

## 2027-01-02
- data/pw.json ps “A team’s scores are excellent…” (id 2rtmcr): answer index pointed to “Remove it so the team’s results are not distorted” (broken when options were re-balanced on 5 Dec) → “Treat it as a signal and look for related evidence”, matching the explanation.
- data/pw.json pd “Engagement in a division is 71%…” (id 10w3ypz): same bug, answer was “Poor — clearly behind the benchmark” → “Above the company but below the benchmark”.
- data/pw.json pl unfair dismissal qualifying period (id 7makol): reworded for after the date — “Since 1 January 2027 … six months”, applies where the effective date of termination is on/after 1 Jan 2027 (Hill Dickinson 21 Dec 2026; Littler/JD Supra 30 Nov 2026).
- data/pw.json pl compensatory award cap (id 121q64p): past tense, “removed for EDTs on/after 1 January 2027” with the old cap (lower of £123,543 or 52 weeks’ pay) (Hill Dickinson; Norton Rose Fulbright 31 Dec 2026).
- data/pw.json pl NDAs (id xb3q8o): “expected by January 2027” → “from 31 January 2027 under the latest timetable” (Hill Dickinson; Norton Rose Fulbright).
- data/pw.json pl action plans (id rxnb09): “mandatory April 2027” was not supported → mandatory planned for 2027, no date set in law yet; voluntary since April 2026 (WPC HR tracker 14 Oct 2026; Bates Wells; Brabners).
- data/pw.json pl fire and rehire (id 1yiz3kd): reworded as “scheduled … in the latest timetable”; expected 22 March 2027 after the 22 Oct 2026 timetable update (Norton Rose Fulbright; Littler).
- data/pw.json: 9 wrong options lengthened slightly (no meaning change) so the correct option is not the longest.
- data/rs.json: fictional names Leila → Lucy (id p7z5u4; Turkish “Lucy de”), Dev → Dan (id froqm4).
- data/rr.json: fictional name Priya → Rachel in “Office move” and “The library volunteer rota” (titles unchanged).
- data/sb.json (id ryem30): near-duplicate of the other coffee-stain spotlight-effect scenario → replaced with a new hindsight-bias scenario (new id).
- data/tl.json: 24 events added in December were appended out of order → array put back in year order (no text changes).
- Verified unchanged: Saturn still has the most moons; 2026 Turner Prize — Simeon Barclay for “The Ruin”, shortlist Freije/Humeau/Sasraku, in Middlesbrough (MIMA), 2027 at Tate St Ives (tate.org.uk, 10 Dec 2026); ERA 2025 Royal Assent 18 Dec 2025, SSP day one 6 Apr 2026, protective award 180 days 6 Apr 2026, Fair Work Agency 7 Apr 2026, tribunal time limit 6 months from 1 Oct 2026, ‘all reasonable steps’ harassment duty from 30 Oct 2026; EU AI Act Digital Omnibus (Reg. 2026/1744, OJ 24 Jul 2026, in force 27 Jul 2026) moved Annex III employment AI to 2 Dec 2027 (fontvera.eu, DLA Piper, Secure Privacy); other 2026 award questions verified last month; dilemma polls unchanged since last check (new dilemmas have no poll).
- New report editions: CIPD Good Work Index 2026 (July 2026) → 2 new Trends questions added (mental-health harm 25%, unchanged from 2025; 34% use gen AI monthly, two-thirds untrained). No newer Gallup SOGW, Qualtrics EX Trends (2026 is latest), Perceptyx State of Employee Listening, SurveyMonkey Trends or CIPD Health and wellbeing edition found.
- People & Work items added (14 + 2 above): pc regretted turnover, social desirability bias; ps chasing non-respondents, six-month qualifying period for new starters; pd eNPS change, turnover rates by team; pa mean gender pay gap (12.5%), retention programme ROI (net cost £30k) — calculations checked in python; pt Perceptyx Workforce Panel (published 8 Dec 2026, 2,426 employees): 39% say AI impact on their role clearly communicated (62% execs, 25% ICs), 67% vs 28% fully engaged with/without input on AI time savings; pl trade union rights statement for new starters from 1 Jan 2027, tipping Code of Practice from 1 Jan 2027 (Hill Dickinson; Norton Rose Fulbright); pv harassment duty listening, fair and trusted AI in people analytics.
- pw giveaway check: before 0 over 1.3×, correct option strictly longest in 52/143 (36%); after 0 over 1.3×, 50/157 (32%).
- Help translations: 6 strings added per language (fr, de, it, es) for renamed people and the new Spot the Bias item; fixed Lucy’s gender in it/es; spot-checked 10 random entries per language, no mistranslations found. Coverage: fr, de, it, es 2331/2331.
- Items reviewed: 949 questions (gk 201, en 191, wf 166, rs 130, es 60, ar 151, sb 50), 24 reading passages / 96 questions, 27 dilemmas, 32 riddles, 28 Word Groups, 106 timeline events, 5 Higher-or-Lower categories, 6 Behind-the-news pieces, 163 People & Work items (full read of everything added since 2 Dec; time-sensitivity scan of all).

## 2026-12-27 (reports)
- No open "Reported questions" issues in OnurOzgan/brain-gym this week — nothing to fix.

## 2026-12-20 (reports)
- No open "Reported questions" issues in OnurOzgan/brain-gym this week — nothing to fix.

## 2026-12-13 (reports)
- No open "Reported questions" issues in OnurOzgan/brain-gym this week — nothing to fix.

## 2026-12-06 (reports)
- No open "Reported questions" issues in OnurOzgan/brain-gym this week — nothing to fix.

## 2026-12-02
- data/hl.json (mountains): removed K2 (8,611 m) — only 2.8% below Everest (8,849 m), under the 3% minimum gap → added Matterhorn (4,478 m) instead.
- data/gk.json #157: duplicated #98 (both on the Hawthorne effect) → now asks about the placebo effect (same options, answer "Placebo effect").
- data/en.json #142 "She's one of the ___ people I know": distractor "most kind" is arguably acceptable English → "most kindest" (clearly wrong); explanations updated.
- data/wf.json #94 "A person who buys goods or services": distractor "consumer" also fits the definition → "customs"; en/tr explanations updated.
- data/rs.json #85 (LISTEN anagram): "SILENT" alone was also a correct answer → options now "SILENT only / LISTED only / TINSEL only / Both SILENT and TINSEL".
- data/sb.json #14 (late colleague): distractor "Self-serving bias" could also fit → "Anchoring".
- data/sb.json #28 (actor endorsing a supplement): distractor "Halo effect" could also fit → "Straw man".
- data/dl.json "trolley" poll: "roughly 8–9 in 10" → "roughly 8 in 10" per Awad et al. 2020 (PNAS, ~70,000 people in 42 countries, ~81% for the switch case; mpg.de/14386104).
- data/tl.json: 1683 (siege of Vienna) was listed after 1687 (Principia) → array put back in year order (no text changes).
- Verified unchanged (WebSearch): 2026 Oscars (One Battle After Another, Michael B. Jordan, Jessie Buckley, first Best Casting Oscar to Cassandra Kulukundis, "Golden"), 2026 Nobel Literature (Anne Carson), 2026 Booker (M. John Harrison, first sci-fi and oldest winner at 81), 2026 International Booker (Taiwan Travelogue), 2026 Palme d'Or (Fjord), Eurovision 2026 (Bulgaria), 2026 Grammys (Bad Bunny AOTY, "luther" ROTY), Saturn still has the most moons; dilemma polls (Cohn 2019 Science wallets, Bonnefon 2016, Nozick/De Brigard 2010, ultimatum game, one-shot PD ~47% cooperation per Sally 1995).
- Items reviewed: 709 questions (gk 161, en 151, wf 126, rs 90, es 40, ar 111, sb 30), 20 reading passages / 80 questions, 15 dilemmas, 20 riddles, 20 Word Groups, 82 timeline events, 5 Higher-or-Lower categories (54 items), 2 Behind-the-news pieces.
