#!/usr/bin/env bash
#
# T.R.U.E. Code skill test harness.
#
# Two jobs:
#   1. Sanity-check the skill document and the demo fixture corpus
#      (frontmatter, lens coverage, folder structure, non-empty files).
#   2. Exercise the fixtures whose toolchains are installed, so the review
#      runs against code that is known-good and known-syntactically-valid —
#      not against parse errors.
#
# This script does NOT run the skill itself (that is an agent/LLM review).
# Use expected-findings.md as the answer key for that review.
#
set -u

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT" || exit 1

pass=0
fail=0

ok()   { printf '  ok   %s\n' "$*"; pass=$((pass + 1)); }
bad()  { printf '  FAIL %s\n' "$*"; fail=$((fail + 1)); }
skip() { printf '  skip %s\n' "$*"; }

have() { command -v "$1" >/dev/null 2>&1; }

LANGUAGES="go java javascript kotlin python rust typescript"

# ---------------------------------------------------------------------------
echo "== Skill document =="

skill="$ROOT/skill/true-code/SKILL.md"
if [ -f "$skill" ]; then
  ok "SKILL.md exists"
else
  bad "SKILL.md missing: $skill"
fi

if grep -q '^name:[[:space:]]*true-code' "$skill"; then
  ok "frontmatter has name: true-code"
else
  bad "frontmatter missing name: true-code"
fi

if grep -q '^description:' "$skill"; then
  ok "frontmatter has description"
else
  bad "frontmatter missing description"
fi

for pillar in Thoughtful Reliable Understandable Evaluated; do
  if grep -q "## $pillar" "$skill"; then
    ok "documents the $pillar lens"
  else
    bad "missing the $pillar section"
  fi
done

# ---------------------------------------------------------------------------
echo
echo "== Demo corpus structure (expect 1-3 non-empty files per scenario) =="

count_files() {
  if [ ! -d "$1" ]; then
    echo "-1"
    return
  fi
  find "$1" -maxdepth 1 -type f -size +0c | wc -l | tr -d ' '
}

for lang in $LANGUAGES; do
  d="$ROOT/demo/$lang"
  for scenario in good bad; do
    s="$d/$scenario"
    n="$(count_files "$s")"
    if [ "$n" = "-1" ]; then
      bad "$lang/$scenario: directory missing"
    elif [ "$n" -ge 1 ] && [ "$n" -le 3 ]; then
      ok "$lang/$scenario: $n file(s)"
    else
      bad "$lang/$scenario: expected 1-3 files, found $n"
    fi
  done
done

# ---------------------------------------------------------------------------
echo
echo "== Runtime checks =="

# --- Python ------------------------------------------------------------------
if have python3; then
  if ( cd demo/python/good && python3 - <<'PY'
import math
from stats import mean
assert math.isclose(mean([1.0, 2.0, 3.0, 4.0]), 2.5), "positive numbers"
assert mean([5.0]) == 5.0, "single value"
try:
    mean([])
except ValueError:
    pass
else:
    raise AssertionError("mean([]) should raise ValueError")
PY
  ); then
    ok "python/good: behavior correct, empty input raises"
  else
    bad "python/good: behavior check failed"
  fi

  if ( cd demo/python/bad && python3 - <<'PY'
from stats import process
assert process([1.0, 2.0]) == 1.5, "normal case works"
assert process([]) == 0, "silent-zero flaw present"
PY
  ); then
    ok "python/bad: valid syntax, silent-zero flaw present"
  else
    bad "python/bad: check failed"
  fi
else
  skip "python: python3 not installed"
fi

# --- JavaScript ---------------------------------------------------------------
if have node; then
  if ( cd demo/javascript/good && node --test applyDiscount.test.mjs ) >/dev/null 2>&1; then
    ok "javascript/good: node --test passes"
  else
    bad "javascript/good: node --test failed"
  fi

  if ( cd demo/javascript/bad && node --test calc.test.mjs ) >/dev/null 2>&1; then
    ok "javascript/bad: node --test passes (happy-path only; see answer key)"
  else
    bad "javascript/bad: node --test failed"
  fi
else
  skip "javascript: node not installed"
fi

# --- Java ---------------------------------------------------------------------
if have javac; then
  tmp="$(mktemp -d)"
  if javac -d "$tmp" demo/java/good/TemperatureConverter.java demo/java/bad/Convert.java 2>"$tmp/err"; then
    ok "java: main sources compile"
  else
    bad "java: compile failed"
    sed 's/^/      /' "$tmp/err"
  fi
  rm -rf "$tmp"
else
  skip "java: javac not installed"
fi

# --- Toolchains not installed here -------------------------------------------
if have go; then
  skip "go: installed but not wired into this harness yet"
else
  skip "go: go not installed"
fi
if have rustc; then
  skip "rust: rustc installed but not wired into this harness yet"
else
  skip "rust: rustc not installed"
fi
if have kotlinc; then
  skip "kotlin: kotlinc installed but not wired into this harness yet"
else
  skip "kotlin: kotlinc not installed"
fi
if have tsc; then
  skip "typescript: tsc installed but not wired into this harness yet"
else
  skip "typescript: tsc not installed"
fi

# ---------------------------------------------------------------------------
echo
echo "== Summary =="
printf '  passed: %d, failed: %d\n' "$pass" "$fail"
if [ "$fail" -eq 0 ]; then
  echo "  result: OK"
  exit 0
else
  echo "  result: FAILED"
  exit 1
fi
