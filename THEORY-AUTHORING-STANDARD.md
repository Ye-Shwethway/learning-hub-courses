# Theory Authoring Standard

This document is the binding authoring and QC standard for every Learning Hub course pack — both new packs and remediation batches.

---

## 1. Explain → Example → Trace (Every Taught Concept)

Every concept a lesson teaches must include three parts, in this exact order:

1. **Plain explanation** in the author's own words — what the concept is and why it exists.
2. **Worked example** — a concrete, runnable code snippet (or small table/query for SQL) demonstrating the concept.
3. **Narrated trace** — a step-by-step walkthrough of what executes, what values change, what prints, and why.

An example shown without a narrated trace does **not** satisfy this standard.

---

## 2. "Watch out" Notes

Wherever a genuine beginner trap exists for a concept — a silent wrong behaviour, a misleading syntax twin, or a rule that differs from the obvious guess — include a short **`Watch out:`** callout naming the trap and the right behaviour.

If a concept has no genuine beginner trap, do not force or invent a note.

---

## 3. No Forward References — Ever (Mechanically Verified)

An exercise may only demand concepts taught in its **own lesson** or an **earlier lesson** in the pack's displayed teaching order.

Before publishing or remediating any pack, run a mechanical concept-map check:
- Map each lesson to the set of concepts its theory teaches.
- Map each exercise to the set of concepts it demands.
- Verify that every exercise's demanded set is a subset of the cumulative concepts taught up through its lesson (**0 violations**).

Include the check's output (concept map summary and violation count) in the delivery report.

---

## 4. Concept Check Before Code

In any lesson introducing **3 or more new concepts**, place at least one `quiz` or `fill_blank` concept-check exercise on those new concepts **before** the lesson's first `code_runner` exercise.

---

## 5. Distributed Quiz Answer Positions

Correct answers must be spread across option indices (`0`, `1`, `2`, `3`) throughout a pack — never piled at index `0` or any single slot.

Whenever options are authored or reordered:
- Re-verify that `correctIndex` still points to the exact intended correct answer text.
- Re-run the quiz self-check and pack validator (`tools/validate_course.py`).

---

## 6. Key Points Summary

Every lesson ends its theory with a concise **Key Points** summary (typically on the final page of the lesson) recapping the core takeaways before the learner moves to the Exercises tab.

---

## 7. Basis Book & Original Voice

Follow the assigned basis book's concept order and pedagogical progression, rewritten completely in the author's own words. Never copy sentences, explanations, or code verbatim from the basis book. Where the runtime dialect differs from the book's runtime (e.g., SQLite vs MySQL), state the difference openly at the point where it matters.

---

## 8. Paged Theory Convention (`<!-- page -->`)

The Learning Hub app renders lesson theory one page at a time like a book, remembering the learner's page per lesson across restarts.

- Place `<!-- page -->` on its own line at each major section boundary (outside fenced code blocks) to start a new page.
- Keep related sub-points together when splitting would leave a one-line orphan page; put **Key Points** on the final page (or paired with the final short section).
- Unmarked legacy lessons with no `<!-- page -->` markers remain 100% valid under Schema v1.2 and render cleanly as a single page.
