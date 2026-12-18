import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
