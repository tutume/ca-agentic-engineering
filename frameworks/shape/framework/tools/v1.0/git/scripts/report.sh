#!/bin/bash
# scripts/report.sh
# Full commit report (works with Bash 3.2+ on macOS and Bash 5+ on Linux):
# distribution by type, scope, authorship (including autonomous) and effort.
# Usage: bash report.sh [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--json]
# --desde and --ate are still accepted as the former names of --since and --until.

SINCE=""
UNTIL=""
JSON=false

while [ $# -gt 0 ]; do
  case "$1" in
    --since|--desde)
      if [ $# -lt 2 ]; then
        echo "❌ $1 needs a value (e.g. $1 2026-01-01)" >&2
        exit 1
      fi
      SINCE="$2"; shift 2 ;;
    --until|--ate)
      if [ $# -lt 2 ]; then
        echo "❌ $1 needs a value (e.g. $1 2026-12-31)" >&2
        exit 1
      fi
      UNTIL="$2"; shift 2 ;;
    --json)  JSON=true; shift ;;
    *)
      echo "❌ Unknown option: $1 (usage: [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--json])" >&2
      exit 1 ;;
  esac
done

BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

header() { echo -e "\n${BLUE}═══ $1 ═══${NC}"; }

LOG_ARGS=("--pretty=tformat:%H" "--reverse")
[ -n "$SINCE" ] && LOG_ARGS+=("--since=$SINCE")
[ -n "$UNTIL" ] && LOG_ARGS+=("--until=$UNTIL")

COMMITS=$(git log "${LOG_ARGS[@]}" 2>/dev/null || true)
if [ -z "$COMMITS" ]; then
  TOTAL=0
else
  TOTAL=$(printf '%s\n' "$COMMITS" | grep -c ".")
fi

get_trailer() {
  local sha="$1" field="$2" val=""
  val=$(git log -1 --pretty=format:"%B" "$sha" | grep "^$field:" | head -1 | sed "s/^$field: *//")
  if [ -n "$val" ]; then
    echo "$val"
    return
  fi
  git notes show "$sha" 2>/dev/null | grep -i "^$field:" | head -1 | sed "s/^[^:]*: *//" || true
}

get_note_field() {
  local sha="$1" field="$2"
  git notes show "$sha" 2>/dev/null | grep -i "^$field:" | head -1 | sed "s/^[^:]*: *//" || true
}

# "2h 30m", "1h30", "1.5h" and "45m" become minutes.
parse_duration() {
  awk -v d="$1" 'BEGIN {
    gsub(/[[:space:]]/, "", d); total = 0; rest = d
    if (match(d, /[0-9]+(\.[0-9]+)?h/)) {
      total += substr(d, RSTART, RLENGTH - 1) * 60
      rest = substr(d, RSTART + RLENGTH)
      if (rest ~ /^[0-9]+$/) rest = rest "m"
    }
    if (match(rest, /[0-9]+m/)) total += substr(rest, RSTART, RLENGTH - 1)
    printf "%d\n", total
  }'
}

TC_fix=0; TC_feat=0; TC_refactor=0; TC_adapt=0
AM_human=0; AM_ai=0; AM_pair=0; AM_review=0; AM_autonomous=0; AM_unknown=0
TOTAL_HUMAN_MIN=0
TOTAL_AGENT_MIN=0
BREAKING=0
FINANCIAL=0
AUDIT=0
UNCLASSIFIED=0
SCOPES_RAW=""

if [ -n "$COMMITS" ]; then
  while IFS= read -r sha; do
    [ -z "$sha" ] && continue
    msg_header=$(git log -1 --pretty=format:"%s" "$sha")

    if printf '%s\n' "$msg_header" | grep -qE "^(fix|feat|refactor|adapt)\("; then
      type=$(printf '%s\n' "$msg_header" | grep -oE "^(fix|feat|refactor|adapt)")
      scope_raw=$(printf '%s\n' "$msg_header" | grep -oE "\([^)]+\)" | head -1 | tr -d '()')
    else
      type=$(get_note_field "$sha" "type")
      scope_raw=$(get_note_field "$sha" "scope")
    fi

    case "$type" in
      fix)      TC_fix=$((TC_fix + 1)) ;;
      feat)     TC_feat=$((TC_feat + 1)) ;;
      refactor) TC_refactor=$((TC_refactor + 1)) ;;
      adapt)    TC_adapt=$((TC_adapt + 1)) ;;
      *)        UNCLASSIFIED=$((UNCLASSIFIED + 1)); continue ;;
    esac

    if [ -n "$scope_raw" ]; then
      SCOPES_RAW="${SCOPES_RAW}${scope_raw}
"
    fi

    am=$(get_trailer "$sha" "Author-mode" | tr -d '[:space:]')
    [ -z "$am" ] && am="unknown"
    case "$am" in
      human)      AM_human=$((AM_human + 1)) ;;
      ai)         AM_ai=$((AM_ai + 1)) ;;
      pair)       AM_pair=$((AM_pair + 1)) ;;
      review)     AM_review=$((AM_review + 1)) ;;
      autonomous) AM_autonomous=$((AM_autonomous + 1)) ;;
      *)          AM_unknown=$((AM_unknown + 1)) ;;
    esac

    he=$(get_trailer "$sha" "Human-effort")
    ae=$(get_trailer "$sha" "Agent-effort")
    [ -n "$he" ] && TOTAL_HUMAN_MIN=$((TOTAL_HUMAN_MIN + $(parse_duration "$he")))
    [ -n "$ae" ] && TOTAL_AGENT_MIN=$((TOTAL_AGENT_MIN + $(parse_duration "$ae")))

    printf '%s\n' "$msg_header" | grep -q "!:" && BREAKING=$((BREAKING + 1))
    body=$(git log -1 --pretty=format:"%B" "$sha")
    printf '%s\n' "$body" | grep -q "^Financial-impact: yes" && FINANCIAL=$((FINANCIAL + 1))
    printf '%s\n' "$body" | grep -q "^Audit: required" && AUDIT=$((AUDIT + 1))
  done <<EOF
$COMMITS
EOF
fi

json_escape() {
  printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g' | tr '\n' ' '
}

if [ "$JSON" = true ]; then
  SINCE_JSON=$(json_escape "${SINCE:-beginning}")
  UNTIL_JSON=$(json_escape "${UNTIL:-now}")
  cat <<EOF
{
  "total": $TOTAL,
  "period": {"since": "$SINCE_JSON", "until": "$UNTIL_JSON"},
  "by_type": {
    "fix": $TC_fix,
    "feat": $TC_feat,
    "refactor": $TC_refactor,
    "adapt": $TC_adapt
  },
  "by_author_mode": {
    "human": $AM_human,
    "ai": $AM_ai,
    "pair": $AM_pair,
    "review": $AM_review,
    "autonomous": $AM_autonomous,
    "unknown": $AM_unknown
  },
  "effort_minutes": {"human": $TOTAL_HUMAN_MIN, "agent": $TOTAL_AGENT_MIN},
  "flags": {"breaking_changes": $BREAKING, "financial_impact": $FINANCIAL, "audit_required": $AUDIT},
  "unclassified": $UNCLASSIFIED
}
EOF
  exit 0
fi

PERIOD=""
[ -n "$SINCE" ] && PERIOD="since $SINCE"
[ -n "$UNTIL" ] && PERIOD="$PERIOD until $UNTIL"
[ -z "$PERIOD" ] && PERIOD="full history"

echo ""
echo "╔══════════════════════════════════════════════╗"
echo "║     Git Commit Report — $PERIOD"
echo "╚══════════════════════════════════════════════╝"
echo "  Total commits: $TOTAL"

header "By maintenance type"
for pair in "fix:$TC_fix" "feat:$TC_feat" "refactor:$TC_refactor" "adapt:$TC_adapt"; do
  type="${pair%%:*}"
  count="${pair##*:}"
  [ "$TOTAL" -gt 0 ] && pct=$(( count * 100 / TOTAL )) || pct=0
  bars=$((pct / 5))
  bar=""
  if [ "$bars" -gt 0 ]; then
    bar=$(printf '%0.s█' $(seq 1 "$bars"))
  fi
  printf "  %-10s %3d  (%2d%%)  %s\n" "$type" "$count" "$pct" "$bar"
done
[ "$UNCLASSIFIED" -gt 0 ] && echo -e "  ${YELLOW}unknown    $UNCLASSIFIED  (classification pending)${NC}"

header "By scope"
if [ -n "$SCOPES_RAW" ]; then
  printf '%s' "$SCOPES_RAW" | sed '/^$/d' | sort | uniq -c | sort -rn | while read -r cnt sc; do
    printf "  %-25s %d\n" "$sc" "$cnt"
  done
fi

header "By Author-mode"
for pair in "human:$AM_human" "ai:$AM_ai" "pair:$AM_pair" "review:$AM_review" "autonomous:$AM_autonomous" "unknown:$AM_unknown"; do
  am="${pair%%:*}"
  count="${pair##*:}"
  [ "$TOTAL" -gt 0 ] && pct=$(( count * 100 / TOTAL )) || pct=0
  printf "  %-12s %3d  (%2d%%)\n" "$am" "$count" "$pct"
done

header "Recorded effort"
printf "  Human:   %dh %dm\n" $((TOTAL_HUMAN_MIN / 60)) $((TOTAL_HUMAN_MIN % 60))
printf "  Agent:   %dh %dm\n" $((TOTAL_AGENT_MIN / 60)) $((TOTAL_AGENT_MIN % 60))
if [ $((TOTAL_HUMAN_MIN + TOTAL_AGENT_MIN)) -gt 0 ]; then
  total_ef=$((TOTAL_HUMAN_MIN + TOTAL_AGENT_MIN))
  ai_pct=$(( (TOTAL_AGENT_MIN * 100) / total_ef ))
  echo "  % agent: ${ai_pct}% of total recorded effort"
fi

header "Flags"
echo "  Breaking changes:     $BREAKING"
echo "  Financial impact:     $FINANCIAL"
echo "  Audit required:       $AUDIT"
echo ""
