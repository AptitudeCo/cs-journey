# cs-journey — free self-study curricula

Two complete curricula built entirely from **free** resources: free online courses, free
textbooks, free simulators and home labs. No tuition, no enrolment, no admission.

**Start here → [`index.html`](index.html)** (or open either curriculum file directly in a browser —
they are single self-contained files with no build step and they work offline).

| Curriculum | File | What it is |
| --- | --- | --- |
| Computer Science (2-year associate level) | [`Associate_Degree_free.html`](Associate_Degree_free.html) | Year 0 pre-calculus placement diagnostic → Year 1 → Year 2 → optional AI/ML add-on electives. Per block: free courses, books, YouTube lecture series, suggested projects. |
| Electrical Engineering | [`EE_Curriculum_free.html`](EE_Curriculum_free.html) | Year 0 gates (pre-calculus + circuits readiness) → Year 1 → Year 2 → electives, plus appendices: 10-stage lab ladder, tools table, two-tier parts list, 8 h/15 h schedules, pitfalls, free-access status, and a map of which books you already own. |

## Layout

```
index.html                 landing page for both curricula
Associate_Degree_free.html CS curriculum
EE_Curriculum_free.html    EE curriculum
log.md                     weekly learning journal (what I studied / built / got confused by)
DAY1-STATUS.md             where you stopped and how to pick it up
day01/ day02/              daily lessons and exercises
```

## Notes

- Every external link in both curriculum pages was checked against the live site on
  **18 Dec 2026** (HTTP status + page title). A few sites (ngspice, ltspice.com, analog.com,
  razavi.ucsd.edu, university.arm.com) could not be reached from the build machine and are
  flagged as "verify in browser" inside the pages.
- Platform access policies change — Coursera and edX in particular. Appendix F of the EE page
  records what was true on 18 Dec 2026.
- The labs are the part that decides whether this actually works. Do not skip them.
- Mains-voltage work needs supervision; prefer certified adapters and SELV.

## Tools used to build the pages

The verification scripts live on the pi flash drive (`tools/ee/`): `linkcheck.py` checks every
URL in the HTML, `nptel_parse.py` rebuilds the NPTEL course catalogue dump, and
`verified_resources.md` records the verified backbone with access dates.
