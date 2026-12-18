---
name: web-typescript-strict-refactoring
description: >-
  Use when: Enabling `strict: true`, `noUncheckedIndexedAccess`, or `exactOptionalPropertyTypes` in an existing frontend repository. Migrates JavaScript or loosely typed TypeScript codebases to strict mode, eliminating `any` leaks through discriminated unions, type guards, generic constraints, and runtime boundary validation. Produces: Updated `tsconfig.json` with strict compiler flags enabled. | Kích hoạt khi cần: Chuyển đổi TypeScript Strict Mode và Generics An toàn Kiểu - Nâng cấp codebase JavaScript hoặc TypeScript lỏng lẻo lên strict mode, loại bỏ lỗi rò rỉ any bằng discriminated unions, type guards, generic constraints và kiểm tra runtime..
---

# TypeScript Strict Mode Migration and Type-Safe Generics (Chuyển đổi TypeScript Strict Mode và Generics An toàn Kiểu)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-typescript-strict-refactoring`
> **VI Summary:** Nâng cấp codebase JavaScript hoặc TypeScript lỏng lẻo lên strict mode, loại bỏ lỗi rò rỉ any bằng discriminated unions, type guards, generic constraints và kiểm tra runtime.

## 1. When to Use / Khi nào kích hoạt
- Enabling `strict: true`, `noUncheckedIndexedAccess`, or `exactOptionalPropertyTypes` in an existing frontend repository.
- Eliminating pervasive `any`, `as unknown as T`, or non-null assertions (`!`) that cause runtime undefined errors.
- Designing reusable generic hooks, API clients, or form/table components with full type inference.
- Aligning static TypeScript types with runtime API responses using schema inference.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Replace `any` with `unknown` at untrusted boundaries (JSON, localStorage, postMessage, API responses) and narrow via type guards or schemas.
- Make impossible states unrepresentable by modeling state machines with discriminated unions instead of bags of optional flags.
- Prefer type inference over explicit type annotations where TypeScript already derives the exact literal or generic type.
- Incremental strictness: migrate module-by-module using scoped tsconfig or ratcheting lint rules without stalling feature delivery.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **tsconfig.json Configuration** | Current compiler options, path aliases, target/module settings, and desired strictness flags. |
| **Target Modules or Error Log** | Output of `tsc --noEmit` or the specific files/APIs containing `any` or complex generic issues. |
| **Runtime Validation Library** | Preferred schema tool (e.g., Zod, Valibot, ArkType) or whether custom type predicate guards should be written. |
| **Compatibility Constraints** | Public library semver constraints or third-party `.d.ts` type definitions that cannot be modified directly. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Zero Blind Casts Rule: `as Type` is permitted only after a runtime invariant check or for narrow DOM/const assertions (`as const`).
- Indexed Access Safety: with `noUncheckedIndexedAccess: true`, treat `arr[i]` and `record[key]` as `T | undefined` and guard before use.
- Exhaustiveness Formula: `default: { const _exhaustive: never = value; return _exhaustive; }` guarantees compile-time coverage of union variants.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using `// @ts-ignore` instead of `// @ts-expect-error` with an explanatory comment, leaving dead suppressions behind.
- [!] Over-engineering conditional or mapped types that produce unreadable 40-line compiler errors for consumers.
- [!] Silently mutating `Object.keys(obj)` as `Array<keyof typeof obj>` without accounting for extra runtime properties.

### Verification Checklist
- [ ] Updated `tsconfig.json` with strict compiler flags enabled.
- [ ] Refactored modules free of unsafe `any` and blind type assertions.
- [ ] Runtime-validated API/storage boundaries and exhaustive discriminated unions.
- [ ] Clean `tsc --noEmit` and ESLint pass in CI.
