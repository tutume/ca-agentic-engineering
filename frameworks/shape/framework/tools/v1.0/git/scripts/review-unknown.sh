#!/bin/bash
# scripts/review-unknown.sh
# Interactive review of commits that were not classified automatically.
# Usage: bash git-standards/scripts/review-unknown.sh [file]

INPUT_FILE="${1:-commits-to-review.txt}"

if [ ! -f "$INPUT_FILE" ]; then
  echo "No review file found: $INPUT_FILE"
  echo "Run this first: bash git-standards/scripts/classify-retroactive.sh"
  exit 0
fi

TOTAL=$(wc -l < "$INPUT_FILE" | tr -d ' ')
if [ "$TOTAL" -eq 0 ]; then
  echo "✓ No commits to review."
  exit 0
fi

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

DONE=0
SKIPPED=0
QUIT=false

# Allowed scopes come from the project's conf.
CONF_FILE=".cape/commit-standards.conf"
[ ! -f "$CONF_FILE" ] && [ -f "commit-standards.conf" ] && CONF_FILE="commit-standards.conf"
SCOPES=""
if [ -f "$CONF_FILE" ]; then
  for dom in $(git config -f "$CONF_FILE" standards.domains 2>/dev/null); do
    for mod in $(git config -f "$CONF_FILE" "standards.modules-$dom" 2>/dev/null); do
      SCOPES="$SCOPES $dom/$mod"
    done
  done
fi
DEFAULT_SCOPE=$(printf '%s' "$SCOPES" | awk '{print $1}')
DEFAULT_SCOPE="${DEFAULT_SCOPE:-core/api}"

valid_scope() {
  if [ -n "$SCOPES" ]; then
    printf '%s ' "$SCOPES" | grep -qF " $1 "
  else
    printf '%s\n' "$1" | grep -qE '^[a-z0-9-]+/[a-z0-9-]+$'
  fi
}

upsert_classification_note() {
  local sha="$1"
  local new_note="$2"
  local existing preserved merged
  existing=$(git notes show "$sha" 2>/dev/null || true)
  if [ -n "$existing" ]; then
    preserved=$(printf '%s\n' "$existing" | grep -vE '^(type|scope|author-mode|classified):' || true)
    if [ -n "$preserved" ]; then
      merged=$(printf '%s\n\n%s\n' "$preserved" "$new_note")
    else
      merged="$new_note"
    fi
    git notes add -f -m "$merged" "$sha"
  else
    git notes append -m "$new_note" "$sha"
  fi
}

echo ""
echo "╔══════════════════════════════════════════════╗"
echo "║     Manual commit review                     ║"
echo "║     $TOTAL commits to classify                "
echo "╚══════════════════════════════════════════════╝"
echo ""
echo "  s = skip  |  q = quit"
echo ""

while IFS='|' read -r sha author msg <&3; do
  sha=$(echo "$sha" | tr -d ' ')
  msg=$(echo "$msg" | sed 's/^ //')
  [ -z "$sha" ] && continue

  echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
  echo -e "SHA:    ${YELLOW}$sha${NC}"
  echo -e "Author: $author"
  echo -e "Msg:    $msg"
  echo ""

  # show the changed files
  FILES=$(git diff-tree --root --no-commit-id -r --name-only "$sha" 2>/dev/null | head -8)
  if [ -n "$FILES" ]; then
    echo "Files:"
    echo "$FILES" | sed 's/^/  /'
    echo ""
  fi

  # type
  echo "Type:"
  echo "  1) fix      — corrective (something broken)"
  echo "  2) feat     — perfective (new capability)"
  echo "  3) refactor — preventive (no behavior change)"
  echo "  4) adapt    — adaptive (environment changed)"
  echo "  s) skip"
  echo "  q) quit"
  if ! read -r -p "  → " TYPE_OPT; then
    QUIT=true
    break
  fi

  case "$TYPE_OPT" in
    1) TYPE="fix" ;;
    2) TYPE="feat" ;;
    3) TYPE="refactor" ;;
    4) TYPE="adapt" ;;
    s) SKIPPED=$((SKIPPED+1)); echo ""; continue ;;
    q) QUIT=true; break ;;
    *) SKIPPED=$((SKIPPED+1)); echo ""; continue ;;
  esac

  # scope
  echo ""
  read -r -p "  Scope (domain/module, Enter = $DEFAULT_SCOPE): " SCOPE || SCOPE=""
  [ -z "$SCOPE" ] && SCOPE="$DEFAULT_SCOPE"
  if ! valid_scope "$SCOPE"; then
    echo "  Invalid scope: $SCOPE (allowed:${SCOPES:- lowercase domain/module}) — commit skipped"
    SKIPPED=$((SKIPPED+1)); echo ""; continue
  fi

  # author-mode
  echo ""
  echo "Author-mode:"
  echo "  1) human   2) ai   3) pair   4) review   5) autonomous   6) unknown"
  read -r -p "  → " AM_OPT || AM_OPT=""

  case "$AM_OPT" in
    1) AUTHOR_MODE="human" ;;
    2) AUTHOR_MODE="ai" ;;
    3) AUTHOR_MODE="pair" ;;
    4) AUTHOR_MODE="review" ;;
    5) AUTHOR_MODE="autonomous" ;;
    *) AUTHOR_MODE="unknown" ;;
  esac

  NOTE="type: $TYPE
scope: $SCOPE
author-mode: $AUTHOR_MODE
classified: manual"

  upsert_classification_note "$sha" "$NOTE"
  echo -e "${GREEN}✓${NC} $sha → $TYPE($SCOPE) [$AUTHOR_MODE]"
  DONE=$((DONE+1))
  echo ""

done 3< "$INPUT_FILE"

echo ""
echo "════════════════════════════════════════"
echo "  Classified:     $DONE"
echo "  Skipped:        $SKIPPED"
echo "════════════════════════════════════════"

# remove the file only if every commit was classified, with no skips and no early exit
if [ "$QUIT" = false ] && [ "$SKIPPED" -eq 0 ] && [ "$DONE" -eq "$TOTAL" ]; then
  rm -f "$INPUT_FILE"
  echo "  ✓ $INPUT_FILE removed"
fi
