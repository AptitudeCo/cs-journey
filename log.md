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
