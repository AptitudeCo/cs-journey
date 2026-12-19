# Weekly log — week 1 (Y1 Fall, Intro Programming)

## Day 1
- **What I studied:** CS50 Lecture 0 (scratchpad, functions, conditionals, loops) + Guttag ch. 1.
- **What I built:** `ex01_basics.py` (values, f-strings, true division), `ex02_functions.py`
  (F<->C conversion, banded `describe_temp`, `is_leap_year` with the 400/100/4 rule),
  `ex03_loop.py` (for-loop total vs while-loop total).
- **What confused me:**
  - `52/24` printed `2.17` — `.2f` rounding, not truncation.
  - `describe_temp` returns different labels for the same number depending on the unit you pass in
    (20C -> "mild", 68F -> "hot"). The parameter, not the number, decides.
  - Leap years: 1900 is NOT a leap year (divisible by 100 but not 400), 2000 IS. The naive `y % 4` rule fails.
- **Exact error text:** (paste the first error you hit here)

---

# Weekly review ritual — the feedback loop

The daily entries above are write-only unless you re-read them. This review is the part that
changes what you study next: it turns the journal into evidence instead of a diary.
**When:** end of the last study session of the week. **Time:** 20–30 min. **Rule:** no new
material during the review.

## 1. Retrieve before you reread (10 min)

Close the pages, the notes and the editor. From memory, write down:

1. The three most important ideas of the week, in your own words.
2. One thing you can now do that you could not do last week.
3. The exact error that cost you the most time, and why it happened.

Only then open `log.md` and your notes and mark each item ✅ got it / ⚠️ partial / ❌ nothing.
Rereading feels like knowing; the closed-page test is the only evidence you have.

## 2. Ledger (2 min)

| Week | Dates | Hours planned / actual | Blocks or stages | Retrieval (✅ / 5) | Next action |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |

One row per week, newest last. Do not backfill guesses — blank is more useful than a made-up number.

## 3. Decision rules — the loop closes here

| Signal | Action |
| --- | --- |
| ❌ on 2 or more of the 5 retrieved items | Do not advance. Re-run that block's exercises or lab at the next session, then retest before moving on. |
| Same class of error twice (syntax, units, off-by-one, sign, etc.) | Write a 10-minute drill targeting exactly that class; put it in the +1 day queue. Deliberate practice, not more reading. |
| A week with no build — no code, no circuit, no lab | Stop reading. The next session is build-only. The lab ladder (EE Appendix A) and project ladder (Systems Appendix A) are the real gates. |
| Hours < 80% of what you planned | Scheduling problem, not ability. Switch to the lighter schedule (EE Appendix D, Systems Appendix C, 15 h track in the Four-Year page) rather than cutting labs. |
| Everything ✅, nothing confused you | Material is too easy or the recall questions too shallow. Take the block's project/capstone rung or move to the next block. |
| Felt certain but wrote ❌ | Illusion of knowing. Stop rating confidence; trust only the closed-page test. |
| A ⚠️ survives two weeks | Split it into smaller pieces and rehearse one piece per session until ✅. |

## 4. Spacing queue

- **+1 day:** first 5–10 min of the next session, recall this week's three ideas from memory.
  `day02/LESSON.md` already opens this way — keep it.
- **+7 days:** the next weekly review begins with last week's ✅ / ⚠️ / ❌ items, not with the
  current week.
- **+30 days:** one mixed recall set (three old items + three current); log failures as ❌ in
  that week's ledger row.

No new material in these slots. Spacing beats massing; three focused hours daily beats a weekend binge.

## 5. Copy-paste for next week

```md
## Week N — dates / curriculum + blocks
- **Hours:** planned X, actual Y
- **What I studied:**
- **What I built:** (files, circuits, labs — link them)
- **Exact error text:** (verbatim, and the fix)
- **Closed-page recall:** 1. … 2. … 3. … | the one new ability | the worst error → ✅/⚠️/❌ each
- **Ledger row:** Week N | dates | X / Y | blocks | ✅ n/5 | next action
- **Decision triggered:** (which row of §3, and what changes next week)
- **Into the spacing queue:** (the three items, due +1 / +7 / +30 days)
```
