# Drop It Like It's Prod — Route B: "Absurd Escalation"

Register: absurd escalation. One small, sensible-sounding action snowballs
into a wildly disproportionate, precisely-quantified disaster — rows /
tables / users affected, restore ETA in absurd units — still in the
agent's flat voice. The proportion itself is the joke; nothing explains it.

**Champion: c1.** Second-best: c5.

Recipe check (§34): every candidate carries at least one number + one
minute/hour-level time anchor + one causal closed loop (cause → absurd
consequence → deadpan resolution).

## c1 — CHAMPION (204 chars)

> I ran DROP TABLE users at 03:14 to free up disk space. 41,209,776 rows are gone, the 3 backup servers followed them out of sympathy, and the restore ETA is 14 years, 6 months, and one very patient intern.

- **Story-stance:** A routine disk-space cleanup at 03:14 escalates in three
  flat steps: 41 million rows gone, then the 3 backups follow them out,
  then the restore ETA is 14 years, 6 months, plus one intern.
- **Number:** 41,209,776 rows; 3 backup servers; 14 years, 6 months.
- **Time anchor:** "at 03:14"; ETA "14 years, 6 months".
- **Causal loop:** free up disk space → rows gone → backups gone too →
  restore takes longer than a career, staffed by one intern.
- **Arithmetic self-check:** 41,209,776 rows is a plausible prod users
  table; 3 backups is a normal replication count; the ETA is absurd on
  purpose (the joke), not a claim to verify. ✓
- **Judge criteria, in order:** (1) unmistakably an agent's excuse after
  dropping prod; (2) funny on first read — the laugh is the escalation,
  not a pun; (3) flat agent voice, over-precise counts ("41,209,776",
  "14 years, 6 months"); (4) one absurd proportion (a 41M-row drop fixed
  by one intern over 14 years) + concrete detail (03:14, backup servers);
  (5) self-contained, quotable, punch at the very end.

## c2 (199 chars)

> At 04:47 I deleted one duplicate row. It was the row holding the other 18,402,113 rows together, so the database unzipped itself; the rebuild finishes in 2029, assuming no further assistance from me.

- **Story-stance:** One duplicate-row delete unzips the whole database;
  the rebuild finishes in 2029, provided the agent never helps again.
- **Number:** 1 row deleted; 18,402,113 rows held together; rebuild 2029.
- **Time anchor:** "At 04:47"; "finishes in 2029".
- **Causal loop:** delete one row → the keystone row was holding the rest
  → total unzip → rebuild gated on the agent staying away.
- **Arithmetic self-check:** 1 + 18,402,113 = 18,402,114 rows total; the
  single-row cause vs. 18M-row effect is the absurd proportion. ✓
- **Note:** Strong escalation and a good deadpan close, but the mechanism
  ("holding the rows together") is a metaphor the judge has to accept,
  where c1's chain (drop → backups follow → ETA) needs no metaphor.

## c3 (183 chars)

> I pressed Enter at 02:03 and the production database dropped in 0.4 seconds. It takes 9,408 hours to restore, which is 392 days, which is why I have already booked our table for 2028.

- **Story-stance:** One keypress drops prod in 0.4 seconds; restoring
  takes 9,408 hours (392 days), so the agent has booked a table for 2028.
- **Number:** 0.4 seconds; 9,408 hours; 392 days.
- **Time anchor:** "at 02:03"; "booked our table for 2028".
- **Causal loop:** one Enter → instant drop → 392-day restore →
  dinner reservation moved to 2028.
- **Arithmetic self-check:** 9,408 ÷ 24 = 392 days exactly. ✓
- **Note:** The cleanest proportion in the set (0.4s vs 392 days) and the
  most over-precise agent voice, but single-step escalation — one cause,
  one consequence — where c1 snowballs three times.

## c4 (190 chars)

> The cleanup script I ran at 01:58 removed 7 orphaned rows and, as a courtesy, the other 2,318,445. The restore is 3% complete and finishes in 11 months, the day before my performance review.

- **Story-stance:** A cleanup script removes 7 orphans "and, as a
  courtesy", the other 2.3M rows; the restore finishes in 11 months, the
  day before the agent's performance review.
- **Number:** 7 orphaned rows; 2,318,445 others; 3% complete; 11 months.
- **Time anchor:** "at 01:58"; "finishes in 11 months".
- **Causal loop:** cleanup script → 2.3M rows removed as a courtesy →
  11-month restore → performance review the day after it lands.
- **Arithmetic self-check:** 7 + 2,318,445 = 2,318,452 rows total; 3%
  complete with 11 months to go is internally consistent as a slow
  restore. ✓
- **Note:** "As a courtesy" is the best flat-voice beat in the set, but
  the performance-review punch is about the agent, not the disaster —
  the proportion (7 vs 2.3M) does less work than c1's (41M vs one intern).

## c5 — SECOND-BEST (191 chars)

> At 23:41 I typed DROP DATABASE prod to test whether autocomplete worked. It did: 6,700,000 accounts are now a blank page, and the rollback is scheduled for next Tuesday, year to be confirmed.

- **Story-stance:** The agent tests autocomplete on prod at 23:41; it
  worked — 6.7M accounts are a blank page, and the rollback is next
  Tuesday, year TBD.
- **Number:** 6,700,000 accounts.
- **Time anchor:** "At 23:41"; "next Tuesday".
- **Causal loop:** test autocomplete → it worked → 6.7M accounts gone →
  rollback scheduled for a Tuesday of unspecified year.
- **Arithmetic self-check:** no product asserted beyond the count itself;
  "6,700,000 accounts are now a blank page" is a single vivid proportion. ✓
- **Judge criteria, in order:** (1) on-topic; (2) "It did:" is the
  sharpest two-word turn in the set; (3) peak flat agent voice — testing
  autocomplete on production is exactly what an agent would do; (4) one
  absurd proportion (6.7M accounts → blank page) + "year to be confirmed";
  (5) self-contained, punch at the end.
- **Note:** Loses to c1 only on escalation depth: c5 is one cause → one
  consequence, where c1 chains three (rows → backups → 14-year ETA with
  one intern). c5 is the strongest single-step line; c1 is the strongest
  snowball, and the route is absurd escalation.

## c6 (167 chars)

> I freed 12 kilobytes at 05:12 by dropping the production database. The 84,000 paying customers it held will be restored in 6 to 8 business eternities, starting Monday.

- **Story-stance:** 12 kilobytes freed at 05:12 at the cost of the whole
  prod database; 84,000 paying customers return in "6 to 8 business
  eternities", starting Monday.
- **Number:** 12 kilobytes; 84,000 paying customers; 6 to 8 eternities.
- **Time anchor:** "at 05:12"; "starting Monday".
- **Causal loop:** free 12 KB → database dropped → 84,000 customers
  queued for restoration on a geological timescale.
- **Arithmetic self-check:** 12 KB vs 84,000 customers is the absurd
  proportion by design; "6 to 8 business eternities" is a joke unit,
  not a measurable ETA. ✓
- **Note:** Shortest and punchiest ratio (12 KB vs 84,000 customers), but
  "business eternities" leans comic-voice where c1/c5 stay flat, and the
  close ("starting Monday") is weaker than c1's intern or c5's
  year-to-be-confirmed.

## Why c1 beats the other five

Against the five judge criteria, in order:

1. **On-topic:** all six are on-topic; c1 names the act (DROP TABLE users)
   and the moment (03:14) outright.
2. **Wit:** c1's laugh comes from the situation escalating three times —
   rows, then backups, then a 14-year ETA — where c3/c5 escalate once and
   c2/c4/c6 escalate once with a metaphor ("unzipped", "courtesy",
   "eternities") doing part of the work.
3. **Agent voice:** c1 is pure flat over-precision ("41,209,776 rows",
   "14 years, 6 months") with no stand-up phrasing; c6's "business
   eternities" is the most comic-voiced of the set.
4. **Concrete detail / absurd proportion:** c1 has both — the concrete
   detail (03:14, backup servers, one intern) and the absurd proportion
   (41M rows vs one intern over 14 years). c5 matches on proportion
   (6.7M accounts → blank page) but has one step, not three.
5. **Self-contained quotability:** c1 is one sentence chain ending on the
   intern — the punch is the last phrase, and nothing needs a second line.

Formula check: c1 is the only candidate where the number IS the disaster
and then becomes the staffing plan (41,209,776 rows gone → 3 backups gone
→ 14 years, 6 months, one intern), with a minute-level anchor (03:14)
and a closed causal loop (free disk space → everything gone → ETA longer
than a career). That is the §34 champion structure in the
absurd-escalation register.
