# cs-journey — free self-study curricula

Three complete curricula built entirely from **free** resources: free online courses, free
textbooks, free simulators and home labs. No tuition, no enrolment, no admission.

**Start here → [`index.html`](index.html)** (or open either curriculum file directly in a browser —
they are single self-contained files with no build step and they work offline).

| Curriculum | File | What it is |
| --- | --- | --- |
| Computer Science (2-year associate level) | [`Associate_Degree_free.html`](Associate_Degree_free.html) | Year 0 pre-calculus placement diagnostic → Year 1 → Year 2 → optional AI/ML add-on electives. Per block: free courses, books, YouTube lecture series, suggested projects. |
| Electrical Engineering | [`EE_Curriculum_free.html`](EE_Curriculum_free.html) | Year 0 gates (pre-calculus + circuits readiness) → Year 1 → Year 2 → electives, plus appendices: 10-stage lab ladder, tools table, two-tier parts list, 8 h/15 h schedules, pitfalls, free-access status, and a map of which books you already own. |
| Systems Programming & AI Infrastructure | [`Systems_Programming_free.html`](Systems_Programming_free.html) | A Year-3 track after the CS foundations: readiness gate → toolchain → OS & kernels (xv6 labs) → compilers & runtimes → databases & storage → networking, distributed systems & cloud → performance engineering → GPU (CUDA/Triton) → AI infrastructure & inference. Ten-rung project ladder, schedules, free-access status, and a library map — all six core systems texts now owned (Dec 2026); nothing requires a purchase. |
| Four-Year CS/EE — Years 3–4 | [`Four_Year_CS_EE.html`](Four_Year_CS_EE.html) | Upper division of one integrated program building on all three curricula: algorithms & theory, ML & convex optimization, security, advanced architecture, FPGA/SystemVerilog, CMOS VLSI, analog IC, digital communications, control, power electronics, SWE at scale — plus three CS+EE capstones (FPGA ML accelerator recommended). 1,440 hours, honest whole-program ledger, every link independently verified. |
| One-Year Cryptography Curriculum | [`pedagogy/index.html`](pedagogy/index.html) | Twelve months, classical ciphers → post-quantum: built on the PQCrypto 2008 proceedings (12 full-text papers + 9 slide decks), eight reference books, and the free tools CrypTool and SageMath. Week 0 tool setup, a read/do/recall rhythm each month, progress checkboxes, and a capstone bridging to NIST FIPS 203/204/205. |
| The Claude Code Stack, Adapted for Pi | [`Pi_Operating_Stack.html`](Pi_Operating_Stack.html) | Operating course for the agent itself (not a curriculum): AGENTS.md, prompting patterns, extensions as hooks, task state, sub-agents, teams, worktrees, dynamic workflows, skills, cost control. Adapted from Jason Zhou's Claude Code playbook; fact-checked against the installed pi docs. |

## Layout

```
index.html                 landing page for all three curricula
Associate_Degree_free.html CS curriculum
EE_Curriculum_free.html    EE curriculum
Systems_Programming_free.html  Systems / AI-infrastructure track (after CS Year 2)
Four_Year_CS_EE.html       Years 3-4 upper division of the integrated CS/EE program
pedagogy/index.html        one-year cryptography curriculum (+ assets/ with the PQCrypto 2008 papers and slides)
Pi_Operating_Stack.html    the pi operating course (agent tooling, not a curriculum)
log.md                     weekly learning journal + weekly review ritual (retrieval test, ledger,
                           decision rules, spacing queue — the feedback loop that sets next week's work)
DAY1-STATUS.md             where you stopped and how to pick it up
day01/ day02/              daily lessons and exercises
```

## Notes

- Every external link in the curriculum pages was checked against the live site on
  **18 Dec 2026** (HTTP status + page title). A few sites (ngspice, ltspice.com, analog.com,
  razavi.ucsd.edu, university.arm.com; Wikipedia and the CMU 15-445 course host for the Systems page)
  could not be reached from the build machine and are
  flagged as "verify in browser" inside the pages.
- Platform access policies change — Coursera and edX in particular. Appendix F of the EE page
  records what was true on 18 Dec 2026.
- The labs are the part that decides whether this actually works. Do not skip them.
- `log.md` is not a diary: the weekly review ritual (closed-page retrieval, a one-row ledger,
  decision rules, +1/+7/+30-day spacing queue) is what turns the journal into a decision about
  what to study next. Do the review before opening the next block.
- Mains-voltage work needs supervision; prefer certified adapters and SELV.

## Tools used to build the pages

The verification scripts live on the pi flash drive (`tools/ee/`): `linkcheck.py` checks every
URL in the HTML, `nptel_parse.py` rebuilds the NPTEL course catalogue dump, and
`verified_resources.md` records the verified backbone with access dates.
