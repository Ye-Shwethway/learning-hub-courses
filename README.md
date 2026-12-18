# Learning Hub — Courses

Course packs for the Personal Programming Learning Hub (Flutter Windows app).
Courses are **data, not code**: the app syncs packs from this public repo over
HTTPS and never changes when a new course is added.

## Layout

```text
schema/    JSON Schemas (Schema v1.2): course.schema.json, exercise.schema.json
tools/     validate_course.py — the shared validator (standalone + MCP pre-commit gate)
courses/   one directory per course pack: courses/<course-id>/course.json + modules/
```

## Schema v1.2 rules (binding)

1. **IDs are immutable once published** — course/module/lesson/exercise IDs key
   learner progress. Never rename an ID; add a new one and retire the old.
2. **`test_harness` must NOT use `assert()`** — assertions are stripped in
   compiled builds, so broken code would silently pass. Use explicit `check()`
   calls that throw, and print `ALL_TESTS_PASSED` only after all checks ran.
   PASS requires the marker in stdout **and** exit code 0.
3. **`stdout_exact` compares after normalisation** — trim trailing whitespace
   per line, normalise line endings, ignore a single trailing newline.
4. File layout must mirror the IDs: course dir == course id, module dir ==
   module id, theory/exercise file stems == lesson id.
5. **Exercise types (v1.2):** `code_runner` (starterCode + validation),
   `quiz` (question + options + correctIndex, graded locally by index),
   `fill_blank` (promptText with exactly one `____` marker +
   expectedAnswer, graded trim + case-insensitive + collapsed whitespace).
   Fields must match the type — the validator enforces this (rules A9–A11).

## Validating a pack

```bash
pip install jsonschema
python3 tools/validate_course.py courses/dart-fundamentals
```

The MCP server runs this same validator before committing any lesson change —
invalid content is refused, never committed.

## Courses

| Course | Language | Lessons |
| :--- | :--- | :--- |
| `dart-fundamentals` | Dart | Variables, Strings, Lists & Maps, Functions, if/else |
