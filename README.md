# C1768 — AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals

Courseware for **AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768)**,
a **non-WSQ** commercial short course by Tertiary Infotech Academy Pte Ltd (UEN 201200696W).

- **Duration:** 4 days · 7.5 instructional hours per day (30 hours)
- **Audience:** IT and collaboration administrators, systems engineers and IT project managers preparing to administer Microsoft 365 Copilot and agents
- **Level:** Beginner
- **Mode:** Instructor-led, hands-on practical labs
- **Course page:** https://www.tertiarycourses.com.sg/ab-900-microsoft-365-copilot-and-agent-administration-fundamentals.html

Being a non-WSQ course, this package deliberately contains **no assessment** and no
SSG / SkillsFuture / WSQ funding, TRAQOM, digital-attendance or TGS- reference content.
The `non-wsq-courseware-qa` scan enforces this on every build.

## Contents

| Path | What it is |
|---|---|
| `courseware/` | Slide deck (PPTX + PDF), Lesson Plan (DOCX + PDF), Learner Guide (DOCX + PDF) |
| `courseware/archive/` | Superseded versions (never deleted) |
| `LG-Microsoft 365 Copilot and Agent Administration (C1768).md` | Markdown mirror of the Learner Guide |
| `labs/` | 18 hands-on labs, one folder each, plus an index |
| `.claude/skills/non-wsq-courseware-build/build/` | The single source and the build engine |

## Single source of truth

Every artifact is generated from `course_data.py` (metadata, learning outcomes, the four
topics, the schedule) plus `data_domain1..4.py` (the 18 labs). Nothing is hand-edited in
the PPT, LP, LG or labs — that is what keeps all four artifacts 100% aligned.

```bash
python build_labs.py            # labs/labNN-*/README.md + index
python build_slides.py          # courseware/<title>-<version>.pptx
python build_lesson_plan.py     # courseware/LP-<title>.docx
python build_learner_guide.py   # LG-<title>.md + courseware/LG-<title>.docx
```

PDFs are rendered from the DOCX/PPTX with Microsoft Word / PowerPoint (Word additionally
builds the page-numbered Table of Contents natively) or, on a machine with LibreOffice,
via `build_courseware.sh`.

## Course structure

| Topic | Title | Domain | Labs |
|---|---|---|---|
| 01 | Microsoft 365 Core Services, Identity and Security | Domain 1 · 30–35% | 1–5 |
| 02 | Microsoft Purview — Information Protection and Data Loss Prevention | Domain 2 · 35–40% | 6–9 |
| 03 | Data Governance, Copilot Data Access and Oversharing Control | Domain 2 · 35–40% | 10–13 |
| 04 | Microsoft 365 Copilot and Agent Administration | Domain 3 · 25–30% | 14–18 |

Learners administer **one Microsoft 365 tenant** from Lab 1 to Lab 18, taking it from
unmanaged to Copilot-ready — hardening identity, governing and labelling data, closing
oversharing, then licensing, deploying and monitoring Copilot and a first agent — and
recording every setting in a **Copilot Administration Runbook**.

A worked reference scenario (Straits Advisory Group, a Singapore professional-services
firm) is supplied throughout for learners who cannot use a tenant of their own.

## After any change

1. Edit the single source, never the generated artifacts.
2. Bump `VERSION` and add a `VERSION_HISTORY` row in `course_data.py`.
3. Rebuild all four artifacts, move superseded files to `courseware/archive/`.
4. Run the `non-wsq-courseware-qa` audit before publishing or pushing.
