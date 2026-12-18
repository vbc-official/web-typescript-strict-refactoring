#!/usr/bin/env python3
"""Python runner and input validator for web-typescript-strict-refactoring."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "003",
  "slug": "web-typescript-strict-refactoring",
  "title": "TypeScript Strict Mode Migration and Type-Safe Generics",
  "description": "Migrates JavaScript or loosely typed TypeScript codebases to strict mode, eliminating `any` leaks through discriminated unions, type guards, generic constraints, and runtime boundary validation.",
  "category": "Frontend & Web Engineering",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "tsconfig.json Configuration",
      "detail": "Current compiler options, path aliases, target/module settings, and desired strictness flags."
    },
    {
      "field": "Target Modules or Error Log",
      "detail": "Output of `tsc --noEmit` or the specific files/APIs containing `any` or complex generic issues."
    },
    {
      "field": "Runtime Validation Library",
      "detail": "Preferred schema tool (e.g., Zod, Valibot, ArkType) or whether custom type predicate guards should be written."
    },
    {
      "field": "Compatibility Constraints",
      "detail": "Public library semver constraints or third-party `.d.ts` type definitions that cannot be modified directly."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Baseline Compiler Diagnostics",
      "actions": [
        "Run `tsc --noEmit` with target strict flags enabled in a temporary check config to categorize errors by rule (`strictNullChecks`, `noImplicitAny`, `noUncheckedIndexedAccess`).",
        "Prioritize shared types, API response contracts, and core utilities first so downstream fixes cascade automatically."
      ]
    },
    {
      "stepTitle": "Harden External Data Boundaries",
      "actions": [
        "Replace unvalidated `res.json() as MyType` casts with schema parsing (`Schema.parse` / `safeParse`) or explicit type predicates.",
        "Type `catch (err: unknown)` blocks using `err instanceof Error` or structured error-narrowing helpers."
      ]
    },
    {
      "stepTitle": "Refactor Loose Objects into Discriminated Unions",
      "actions": [
        "Convert multi-flag interfaces (e.g., `{ loading?: boolean; data?: T; error?: Error }`) into tagged unions (`{ status: 'loading' } | { status: 'success'; data: T } | { status: 'error'; error: Error }`).",
        "Add `satisfies never` exhaustiveness checks in `switch` statements so new union variants trigger compile errors if unhandled."
      ]
    },
    {
      "stepTitle": "Author Constrained Generics and Utility Types",
      "actions": [
        "Apply `extends` constraints and `keyof` / indexed access types (`T[K]`) to generic components and hooks for accurate autocomplete.",
        "Use `satisfies` when declaring config maps or design token dictionaries to preserve literal keys while validating shape."
      ]
    },
    {
      "stepTitle": "Lock In Strictness Gates",
      "actions": [
        "Enable strict flags in `tsconfig.json` and configure `@typescript-eslint/no-explicit-any` and `no-unsafe-*` rules.",
        "Run full typecheck, unit tests, and production build to confirm zero regressions."
      ]
    }
  ],
  "rules": [
    "Zero Blind Casts Rule: `as Type` is permitted only after a runtime invariant check or for narrow DOM/const assertions (`as const`).",
    "Indexed Access Safety: with `noUncheckedIndexedAccess: true`, treat `arr[i]` and `record[key]` as `T | undefined` and guard before use.",
    "Exhaustiveness Formula: `default: { const _exhaustive: never = value; return _exhaustive; }` guarantees compile-time coverage of union variants."
  ],
  "pitfalls": [
    "Using `// @ts-ignore` instead of `// @ts-expect-error` with an explanatory comment, leaving dead suppressions behind.",
    "Over-engineering conditional or mapped types that produce unreadable 40-line compiler errors for consumers.",
    "Silently mutating `Object.keys(obj)` as `Array<keyof typeof obj>` without accounting for extra runtime properties."
  ],
  "checklist": [
    "Updated `tsconfig.json` with strict compiler flags enabled.",
    "Refactored modules free of unsafe `any` and blind type assertions.",
    "Runtime-validated API/storage boundaries and exhaustive discriminated unions.",
    "Clean `tsc --noEmit` and ESLint pass in CI."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
