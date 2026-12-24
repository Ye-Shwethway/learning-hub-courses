#!/usr/bin/env python3
"""Learning Hub course pack validator — Schema v1.2 + audit rules.

Validates one course pack directory (the directory containing course.json)
against schema/course.schema.json and schema/exercise.schema.json, and
enforces the audited schema rules:

  A1. test_harness testCode must NOT contain 'assert(' — Dart assertions are
      stripped in compiled builds, so assert-based tests silently pass
      broken code. The standard is explicit check() calls that throw, and
      an 'ALL_TESTS_PASSED' marker printed only after all checks ran.
  A2. test_harness testCode must contain the 'ALL_TESTS_PASSED' marker.
  A3. stdout_exact exercises must carry a non-empty expectedOutput
      (compared after normalisation by the app: trim trailing whitespace
      per line, normalise line endings, ignore one trailing newline).
  A4. Every theoryFile / exerciseFile referenced from course.json exists.
  A5. IDs match the filesystem: course dir name == course id, module dir
      name == module id, theory/exercise file stems == lesson id, and the
      exercise file's lessonId == lesson id. (IDs are immutable once
      published — they key learner progress.)
  A6. Module, lesson and exercise IDs are unique within their scope.
  A7. The starterCode of a test_harness exercise must NOT contain
      'void main(' — under Option A the harness is a separate file
      (test_runner.dart) with its own main() that imports the learner's
      solution.dart, so the starter is the bare function skeleton only.
  A8. (Option A, language 'dart') A test_harness exercise's testCode
      must begin with "import 'solution.dart';" as its first line — the
      app writes testCode verbatim to test_runner.dart, which imports
      the learner's solution.dart; without the import the harness does
      not compile.
  A9. (v1.2) A quiz exercise's correctIndex must point inside its
      options list (0 <= correctIndex < len(options)) — JSON Schema
      cannot express this cross-field range.
  A10. (v1.2) A fill_blank exercise's promptText must contain exactly
      one '____' marker, and expectedAnswer must be non-empty after
      trimming (the app grades trim + case-insensitive + collapsed
      whitespace, so a whitespace-only answer could never be matched
      intentionally).
  A11. (v1.2) Exercise fields must match the exercise type: quiz and
      fill_blank carry no starterCode/validation (no runner is
      involved), and code_runner carries no question/options/
      correctIndex/promptText/expectedAnswer. Mixed shapes are
      authoring mistakes, not extensions.

Usage:
    python3 validate_course.py <course-pack-dir> [--schema-dir <dir>]

Exit code 0 = PASS, 1 = FAIL (errors printed, one per line).
Importable: validate_pack(pack_dir, schema_dir=None) -> list[str] of errors
(empty list = valid). The MCP server uses this as its pre-commit gate.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _default_schema_dir() -> Path:
    # tools/validate_course.py -> repo root is the parent of tools/
    return Path(__file__).resolve().parent.parent / "schema"


def _load_json(path: Path, errors: list[str], label: str):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"{label}: file not found: {path}")
    except json.JSONDecodeError as exc:
        errors.append(f"{label}: invalid JSON in {path}: {exc}")
    return None


def _schema_errors(instance, schema, label: str) -> list[str]:
    try:
        import jsonschema
    except ImportError:
        return [f"{label}: python package 'jsonschema' is required for validation"]
    validator = jsonschema.Draft7Validator(schema)
    out = []
    for err in sorted(validator.iter_errors(instance), key=lambda e: list(e.path)):
        where = "/".join(str(p) for p in err.path) or "<root>"
        out.append(f"{label}: schema violation at {where}: {err.message}")
    return out


def validate_pack(pack_dir, schema_dir=None) -> list[str]:
    """Return a list of validation error strings; empty list means valid."""
    pack = Path(pack_dir)
    errors: list[str] = []
    sdir = Path(schema_dir) if schema_dir else _default_schema_dir()

    course_schema = _load_json(sdir / "course.schema.json", errors, "course.schema")
    exercise_schema = _load_json(sdir / "exercise.schema.json", errors, "exercise.schema")
    if errors:
        return errors

    if not pack.is_dir():
        return [f"course pack directory not found: {pack}"]

    course = _load_json(pack / "course.json", errors, "course.json")
    if course is None:
        return errors

    errors.extend(_schema_errors(course, course_schema, "course.json"))
    if errors:
        return errors

    # A5 (course level): directory name must equal the course id.
    if pack.name != course["id"]:
        errors.append(
            f"A5: course directory name '{pack.name}' != course id '{course['id']}'"
        )

    seen_modules: set[str] = set()
    seen_lessons: set[str] = set()
    for module in course["modules"]:
        mid = module["id"]
        if mid in seen_modules:
            errors.append(f"A6: duplicate module id '{mid}'")
        seen_modules.add(mid)

        module_dir = pack / "modules" / mid
        if not module_dir.is_dir():
            errors.append(f"A5: module directory missing: modules/{mid}")
            continue

        for lesson in module["lessons"]:
            lid = lesson["id"]
            if lid in seen_lessons:
                errors.append(f"A6: duplicate lesson id '{lid}'")
            seen_lessons.add(lid)

            theory_rel = lesson["theoryFile"]
            exercise_rel = lesson["exerciseFile"]

            # A5: files must live in this module's directory, stems == lesson id.
            if Path(theory_rel).parent != Path("modules") / mid:
                errors.append(f"A5: lesson '{lid}' theoryFile not in modules/{mid}: {theory_rel}")
            if Path(theory_rel).stem != lid:
                errors.append(f"A5: lesson '{lid}' theory file stem '{Path(theory_rel).stem}' != lesson id")
            if Path(exercise_rel).parent != Path("modules") / mid:
                errors.append(f"A5: lesson '{lid}' exerciseFile not in modules/{mid}: {exercise_rel}")
            ex_stem = Path(exercise_rel).name[: -len(".ex.json")] if exercise_rel.endswith(".ex.json") else None
            if ex_stem != lid:
                errors.append(f"A5: lesson '{lid}' exercise file stem '{ex_stem}' != lesson id")

            # A4: referenced files must exist.
            theory_path = pack / theory_rel
            exercise_path = pack / exercise_rel
            if not theory_path.is_file():
                errors.append(f"A4: theory file missing: {theory_rel}")
            if not exercise_path.is_file():
                errors.append(f"A4: exercise file missing: {exercise_rel}")
                continue

            ex_doc = _load_json(exercise_path, errors, f"exercise file {exercise_rel}")
            if ex_doc is None:
                continue
            errors.extend(_schema_errors(ex_doc, exercise_schema, f"exercise file {exercise_rel}"))

            # A5: the exercise file's lessonId must match the lesson id.
            if ex_doc.get("lessonId") != lid:
                errors.append(
                    f"A5: exercise file {exercise_rel} lessonId '{ex_doc.get('lessonId')}' != lesson id '{lid}'"
                )

            seen_exercises: set[str] = set()
            for ex in ex_doc.get("exercises", []):
                eid = ex.get("id")
                if eid in seen_exercises:
                    errors.append(f"A6: duplicate exercise id '{eid}' in lesson '{lid}'")
                seen_exercises.add(eid)

                # A11 (v1.2/v1.3): fields must match the exercise type.
                ex_type = ex.get("type")
                foreign = {
                    "code_runner": ("question", "options", "correctIndex", "promptText", "expectedAnswer", "terminalLab"),
                    "quiz": ("starterCode", "validation", "promptText", "expectedAnswer", "terminalLab"),
                    "fill_blank": ("starterCode", "validation", "question", "options", "correctIndex", "terminalLab"),
                    "terminal_lab": ("starterCode", "validation", "question", "options", "correctIndex", "promptText", "expectedAnswer"),
                }.get(ex_type, ())
                for field in foreign:
                    if field in ex:
                        errors.append(
                            f"A11: exercise '{eid}' (lesson '{lid}') is type '{ex_type}' but carries "
                            f"'{field}', which belongs to another exercise type"
                        )
                if ex_type == "quiz":
                    # A9: correctIndex must point inside options.
                    options = ex.get("options") or []
                    idx = ex.get("correctIndex")
                    if not isinstance(idx, int) or not (0 <= idx < len(options)):
                        errors.append(
                            f"A9: exercise '{eid}' (lesson '{lid}') quiz correctIndex {idx!r} "
                            f"is outside its {len(options)} options"
                        )
                elif ex_type == "fill_blank":
                    # A10: exactly one blank marker; answer non-blank.
                    markers = str(ex.get("promptText", "")).count("____")
                    if markers != 1:
                        errors.append(
                            f"A10: exercise '{eid}' (lesson '{lid}') fill_blank promptText contains "
                            f"{markers} '____' markers; exactly one is required"
                        )
                    if not str(ex.get("expectedAnswer", "")).strip():
                        errors.append(
                            f"A10: exercise '{eid}' (lesson '{lid}') fill_blank expectedAnswer is empty/whitespace"
                        )
                elif ex_type == "terminal_lab":
                    # A12 (v1.3): terminal_lab must have non-empty goalChecks.
                    lab = ex.get("terminalLab") or {}
                    if not isinstance(lab.get("goalChecks"), list) or len(lab["goalChecks"]) == 0:
                        errors.append(
                            f"A12: exercise '{eid}' (lesson '{lid}') terminal_lab requires at least one goalCheck"
                        )

                validation = ex.get("validation", {})
                mode = validation.get("mode")
                if mode == "test_harness":
                    test_code = validation.get("testCode", "")
                    # A1: assert() is forbidden in harness code.
                    if "assert(" in test_code:
                        errors.append(
                            f"A1: exercise '{eid}' (lesson '{lid}') testCode contains 'assert(' — "
                            "assertions are stripped in compiled builds; use explicit check() throws instead"
                        )
                    # A7: starter code must not define main() — under
                    # Option A the harness lives in its own file
                    # (test_runner.dart) with its own main(); the starter
                    # is the bare function skeleton only.
                    starter_code = ex.get("starterCode", "")
                    if "void main(" in starter_code:
                        errors.append(
                            f"A7: exercise '{eid}' (lesson '{lid}') starterCode contains 'void main(' — "
                            "under Option A the harness is a separate test_runner.dart with its own main(); "
                            "starter code must be the function skeleton only"
                        )
                    # A8 (Option A, dart): testCode is written verbatim to
                    # test_runner.dart and must import solution.dart.
                    if course.get("language") == "dart":
                        first_line = test_code.split("\n", 1)[0].strip() if test_code else ""
                        if first_line != "import 'solution.dart';":
                            errors.append(
                                f"A8: exercise '{eid}' (lesson '{lid}') testCode must begin with "
                                "\"import 'solution.dart';\" as its first line (Option A: the app writes "
                                "testCode verbatim to test_runner.dart, which imports the learner's solution.dart)"
                            )
                    # A2: success marker required.
                    if "ALL_TESTS_PASSED" not in test_code:
                        errors.append(
                            f"A2: exercise '{eid}' (lesson '{lid}') testCode lacks the ALL_TESTS_PASSED marker"
                        )
                elif mode == "stdout_exact":
                    # A3: expected output must be present and non-empty.
                    expected = validation.get("expectedOutput")
                    if expected is None or not str(expected).strip():
                        errors.append(
                            f"A3: exercise '{eid}' (lesson '{lid}') stdout_exact has empty/missing expectedOutput"
                        )
    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Validate a Learning Hub course pack (Schema v1.2).")
    parser.add_argument("pack_dir", help="Course pack directory containing course.json")
    parser.add_argument("--schema-dir", default=None, help="Directory holding course.schema.json / exercise.schema.json")
    args = parser.parse_args(argv)

    errors = validate_pack(args.pack_dir, args.schema_dir)
    if errors:
        print(f"FAIL: {args.pack_dir} ({len(errors)} error(s))")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"PASS: {args.pack_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
