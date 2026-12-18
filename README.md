# TypeScript Strict Mode Migration and Type-Safe Generics (Chuyển đổi TypeScript Strict Mode và Generics An toàn Kiểu)

> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-typescript-strict-refactoring` | **License:** MIT

- **EN:** Migrates JavaScript or loosely typed TypeScript codebases to strict mode, eliminating `any` leaks through discriminated unions, type guards, generic constraints, and runtime boundary validation.
- **VI:** **Chuyển đổi TypeScript Strict Mode và Generics An toàn Kiểu** - Nâng cấp codebase JavaScript hoặc TypeScript lỏng lẻo lên strict mode, loại bỏ lỗi rò rỉ any bằng discriminated unions, type guards, generic constraints và kiểm tra runtime.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **TypeScript Strict Mode Migration and Type-Safe Generics** (**Chuyển đổi TypeScript Strict Mode và Generics An toàn Kiểu**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Enabling `strict: true`, `noUncheckedIndexedAccess`, or `exactOptionalPropertyTypes` in an existing frontend repository.
- Eliminating pervasive `any`, `as unknown as T`, or non-null assertions (`!`) that cause runtime undefined errors.
- Designing reusable generic hooks, API clients, or form/table components with full type inference.
- Aligning static TypeScript types with runtime API responses using schema inference.

**Sample Prompts (EN / VI):**
- *"Use `web-typescript-strict-refactoring` to execute TypeScript Strict Mode Migration and Type-Safe Generics for my current project."*
- *"Áp dụng skill `web-typescript-strict-refactoring` (Chuyển đổi TypeScript Strict Mode và Generics An toàn Kiểu) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for TypeScript Strict Mode Migration and Type-Safe Generics."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Replace `any` with `unknown` at untrusted boundaries (JSON, localStorage, postMessage, API responses) and narrow via type guards or schemas.
- Make impossible states unrepresentable by modeling state machines with discriminated unions instead of bags of optional flags.
- Prefer type inference over explicit type annotations where TypeScript already derives the exact literal or generic type.
- Incremental strictness: migrate module-by-module using scoped tsconfig or ratcheting lint rules without stalling feature delivery.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **tsconfig.json Configuration** | Current compiler options, path aliases, target/module settings, and desired strictness flags. |
| **Target Modules or Error Log** | Output of `tsc --noEmit` or the specific files/APIs containing `any` or complex generic issues. |
| **Runtime Validation Library** | Preferred schema tool (e.g., Zod, Valibot, ArkType) or whether custom type predicate guards should be written. |
| **Compatibility Constraints** | Public library semver constraints or third-party `.d.ts` type definitions that cannot be modified directly. |

**Sample JSON Payload (`input.json`):**
```json
{
  "tsconfig.json Configuration": "<Current compiler options, path aliases, target/m>",
  "Target Modules or Error Log": "<Output of `tsc --noEmit` or the specific files/A>",
  "Runtime Validation Library": "<Preferred schema tool (e.g., Zod, Valibot, ArkTy>",
  "Compatibility Constraints": "<Public library semver constraints or third-party>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Baseline Compiler Diagnostics
  - Run `tsc --noEmit` with target strict flags enabled in a temporary check config to categorize errors by rule (`strictNullChecks`, `noImplicitAny`, `noUncheckedIndexedAccess`).
  - Prioritize shared types, API response contracts, and core utilities first so downstream fixes cascade automatically.

### Step 2: Harden External Data Boundaries
  - Replace unvalidated `res.json() as MyType` casts with schema parsing (`Schema.parse` / `safeParse`) or explicit type predicates.
  - Type `catch (err: unknown)` blocks using `err instanceof Error` or structured error-narrowing helpers.

### Step 3: Refactor Loose Objects into Discriminated Unions
  - Convert multi-flag interfaces (e.g., `{ loading?: boolean; data?: T; error?: Error }`) into tagged unions (`{ status: 'loading' } | { status: 'success'; data: T } | { status: 'error'; error: Error }`).
  - Add `satisfies never` exhaustiveness checks in `switch` statements so new union variants trigger compile errors if unhandled.

### Step 4: Author Constrained Generics and Utility Types
  - Apply `extends` constraints and `keyof` / indexed access types (`T[K]`) to generic components and hooks for accurate autocomplete.
  - Use `satisfies` when declaring config maps or design token dictionaries to preserve literal keys while validating shape.

### Step 5: Lock In Strictness Gates
  - Enable strict flags in `tsconfig.json` and configure `@typescript-eslint/no-explicit-any` and `no-unsafe-*` rules.
  - Run full typecheck, unit tests, and production build to confirm zero regressions.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Zero Blind Casts Rule: `as Type` is permitted only after a runtime invariant check or for narrow DOM/const assertions (`as const`).
- Indexed Access Safety: with `noUncheckedIndexedAccess: true`, treat `arr[i]` and `record[key]` as `T | undefined` and guard before use.
- Exhaustiveness Formula: `default: { const _exhaustive: never = value; return _exhaustive; }` guarantees compile-time coverage of union variants.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using `// @ts-ignore` instead of `// @ts-expect-error` with an explanatory comment, leaving dead suppressions behind.
- [!] Over-engineering conditional or mapped types that produce unreadable 40-line compiler errors for consumers.
- [!] Silently mutating `Object.keys(obj)` as `Array<keyof typeof obj>` without accounting for extra runtime properties.

### Verification Checklist
- [ ] Updated `tsconfig.json` with strict compiler flags enabled.
- [ ] Refactored modules free of unsafe `any` and blind type assertions.
- [ ] Runtime-validated API/storage boundaries and exhaustive discriminated unions.
- [ ] Clean `tsc --noEmit` and ESLint pass in CI.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/web-typescript-strict-refactoring.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\web-typescript-strict-refactoring` (Windows) or `~/.gemini/config/plugins/web-typescript-strict-refactoring` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/web-typescript-strict-refactoring/` into `.agents/skills/web-typescript-strict-refactoring` or `.claude/skills/web-typescript-strict-refactoring`.

### Repository Layout / Cấu trúc tệp
```text
web-typescript-strict-refactoring/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/web-typescript-strict-refactoring/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
