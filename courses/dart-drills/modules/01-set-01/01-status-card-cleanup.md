# Drill 1: Clean Up a Noisy Status Card

## Context

A teammate left temporary debug lines inside a small Dart status-card printer, and two of the real output lines are out of order. Your job is to clean up the program using comments and exact statement order so the console output matches the production spec.

## Requirements

1. Add a documentation comment (`///`) above `main()` describing what the program prints.
2. Disable the three debug `print(...)` lines using Dart comments (use both `//` and `/* ... */` at least once) — do not let any `[DEBUG]` text reach stdout.
3. Reorder the remaining `print(...)` statements and add the missing closing border line so the program prints the exact 5-line card below.

## Expected Output

```text
+----------------------+
| System: Learning Hub |
| Mode:   Offline OK   |
| Status: Ready        |
+----------------------+
```
