# DAY 1 STATUS — where you stopped, and how to pick it up

**Working copy:** `D:\Pi flashdrive copy  12.3.26\files\cs-journey` ← **source of truth**
**Backup (auto-synced):** `C:\Users\Ahmed\Downloads\Virtual flash drive\files\cs-journey`
**Repo:** https://github.com/AptitudeCo/cs-journey (branch `main`, history preserved)

---

## DONE ✅

| Item | Where | State |
| --- | --- | --- |
| ex01 — values, f-strings, true division | `day01/ex01_basics.py` | ✅ written by you, output correct |
| ex02 — F↔C conversion, banded `describe_temp`, `is_leap_year` | `day01/ex02_functions.py` | ✅ 1900 not leap / 2000 leap / 2024 leap / 2100 not leap |
| ex03 — for-loop total **and** while-loop total | `day01/ex03_loop.py` | ✅ both give 55 |
| VS Code now runs the stick's Python | `.vscode/settings.json`, `Start-VSCode.bat` | ✅ picks 3.12.15, not the host 3.14 |
| `which_python.py` interpreter check | `day01/which_python.py` | ✅ prints `RESULT: STICK` |
| pandas installed into the stick's python | `python/Lib/site-packages` | ✅ 3.1.2 |
| Git history + GitHub remote | `.git` | ✅ 5 commits pushed, SHA-verified |

---

## LEFT — do these next time (≈15 min)

### 1. `day01/ex04_finger_exercises.py` — 3 TODOs still open

The square-root function currently **returns `x/2` with no loop** — that is why
`sqrt(9)` printed `4.5000`. Fix:

```python
def sqrt_guess(x, tolerance=0.0001):
    g = x / 2.0
    while abs(g * g - x) > tolerance:
        g = (g + x / g) / 2
    return g
```

Then loosen `tolerance` to `0.1` and watch the answers get worse.
**Tolerance is a decision, not a fact.**

Then the other two TODOs in that file: the "algorithm for driving between two
destinations" from chapter 1 — first as a comment, then as code.
(Computers are annoyingly literal. Write it the way a computer would obey it.)

### 2. Read `day01/Guttag_ch1_getting_started.pdf` — 9 pages

Chapter 1 "Getting Started": declarative vs imperative knowledge, Heron's square
root, Turing completeness, the halting problem, and the three kinds of error —
**syntax** (caught before run, least dangerous) vs **static semantic** vs
**runtime** (most dangerous: "appears to be doing the right thing but isn't").

### 3. `log.md` — one line still empty

```
- **Exact error text:** (paste the first error you hit here)
```
Paste a real error message. Keep the rest of the bullets — they're good.

### 4. Commit

```powershell
cd "D:\Pi flashdrive copy  12.3.26\files\cs-journey"
& "D:\Pi flashdrive copy  12.3.26\git\cmd\git.exe" add -A
& "D:\Pi flashdrive copy  12.3.26\git\cmd\git.exe" commit -m "Day 1: finger exercises + log"
& "D:\Pi flashdrive copy  12.3.26\git\cmd\git.exe" push origin main
```

---

## HOW TO RUN THINGS (stick = D:)

| What | Command |
| --- | --- |
| Open the project in the stick's VS Code | `D:\Pi flashdrive copy  12.3.26\cs-journey.bat` |
| Run a script from the terminal | `..\..\..\python\python.exe day01\ex04_finger_exercises.py` (from `day01`) |
| Check which Python is running | `..\..\..\python\python.exe which_python.py` |
| Back up D: → C: | `D:\Pi flashdrive copy  12.3.26\sync-cs-journey.bat` |
| Git (the stick's own git) | `& "D:\Pi flashdrive copy  12.3.26\git\cmd\git.exe" ...` |

**Never** run bare `python file.py` — that is the host's 3.14.
Verify with `which_python.py` → must say `RESULT: STICK`.

---

## DAY 2 — already written, ready to go

`day02/LESSON.md` + `day02/ex05_countdown.py`

| Min | Block |
| --- | --- |
| 0–5 | Recall from `log.md` (what does `=` do vs `==`? the 400/100/4 rule?) |
| 5–25 | CS50 Lecture 1 |
| 25–50 | `ex05_countdown.py` — countdown, `input()`, `try/except ValueError`, `print(..., end=, sep=)` |
| 50–58 | Guttag ch. 2, §2.1–2.2 (objects, types, variables, assignment) |
| 58–60 | Append Day 2 to `log.md`, commit |

Same 60-minute slot. Same rule: 3 focused hours daily beats weekend binges.
