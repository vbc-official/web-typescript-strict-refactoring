#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="003"
SKILL_SLUG="web-typescript-strict-refactoring"
REPO_URL="https://github.com/vbc-official/web-typescript-strict-refactoring.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "tsconfig.json Configuration" "Current compiler options, path aliases, target/module settings, and desired strictness flags."
  printf '  - %s: %s\n' "Target Modules or Error Log" "Output of `tsc --noEmit` or the specific files/APIs containing `any` or complex generic issues."
  printf '  - %s: %s\n' "Runtime Validation Library" "Preferred schema tool (e.g., Zod, Valibot, ArkType) or whether custom type predicate guards should be written."
  printf '  - %s: %s\n' "Compatibility Constraints" "Public library semver constraints or third-party `.d.ts` type definitions that cannot be modified directly."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Updated `tsconfig.json` with strict compiler flags enabled."
  printf '%s\n' "2. [ ] Refactored modules free of unsafe `any` and blind type assertions."
  printf '%s\n' "3. [ ] Runtime-validated API/storage boundaries and exhaustive discriminated unions."
  printf '%s\n' "4. [ ] Clean `tsc --noEmit` and ESLint pass in CI."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
