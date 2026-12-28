#!/bin/bash
# scripts/setup.sh
# Full setup of the commit standards system in a git repository.
# Usage: bash git-standards/scripts/setup.sh [--force]

set -e

FORCE=""
for arg in "$@"; do
  case "$arg" in
    --force) FORCE="--force" ;;
    *) echo "❌ Unknown option: $arg (usage: setup.sh [--force])" >&2; exit 1 ;;
  esac
done
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STANDARDS_DIR="$(dirname "$SCRIPT_DIR")"

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

info()    { echo -e "${BLUE}→${NC} $1"; }
success() { echo -e "${GREEN}✓${NC} $1"; }
warn()    { echo -e "${YELLOW}⚠${NC}  $1"; }

# make sure we are inside a git repository
if ! git rev-parse --git-dir >/dev/null 2>&1; then
  echo "❌ Not inside a git repository."
  exit 1
fi

# Never replaces a value the user already set, unless --force is given.
set_git_config() {
  local key="$1" value="$2" current
  current=$(git config --get "$key" || true)
  [ "$current" = "$value" ] && return 0
  if [ -n "$current" ] && [ "$FORCE" != "--force" ]; then
    warn "$key is already set and was kept (use --force to replace it): $current"
    return 0
  fi
  git config --replace-all "$key" "$value"
}

HOOKS_DIR=$(git rev-parse --git-path hooks)
REPO_ROOT=$(git rev-parse --show-toplevel)

# A global or system core.hooksPath would make these hooks apply to every repository.
if [ -n "$(git config --get core.hooksPath || true)" ] && [ -z "$(git config --local --get core.hooksPath || true)" ]; then
  echo "❌ core.hooksPath is set outside this repository: $(git config --get core.hooksPath)" >&2
  echo "   To install the hooks only here: git config core.hooksPath .git/hooks && run setup again." >&2
  exit 1
fi

validate_slug_list() {
  local label="$1" list="$2" item
  if [ -z "$(printf '%s' "$list" | tr -d '[:space:]')" ]; then
    echo "❌ $label cannot be empty." >&2
    return 1
  fi
  for item in $list; do
    if ! printf '%s\n' "$item" | grep -qE '^[a-z0-9][a-z0-9-]*$'; then
      echo "❌ Invalid $label: '$item' (use only lowercase letters, digits and hyphens; no underscore '_')." >&2
      return 1
    fi
  done
  return 0
}

echo ""
echo "╔══════════════════════════════════════════════╗"
echo "║     Git Commit Standards — Setup             ║"
echo "╚══════════════════════════════════════════════╝"
echo ""

# ─── 1. .cape/commit-standards.conf ─────────────────────────────────────────

CONF_TARGET="$REPO_ROOT/.cape/commit-standards.conf"
if [ -f "$REPO_ROOT/commit-standards.conf" ] && [ ! -f "$CONF_TARGET" ]; then
  CONF_TARGET="$REPO_ROOT/commit-standards.conf"
fi

if [ ! -f "$CONF_TARGET" ]; then
  info "Generating .cape/commit-standards.conf..."
  mkdir -p "$REPO_ROOT/.cape"

  read -r -p "  Project name: " PROJECT_NAME
  read -r -p "  System domains (space separated, e.g. core billing infra): " DOMAINS
  DOMAINS=$(printf '%s' "$DOMAINS" | tr -s '[:space:]' ' ' | sed 's/^ //;s/ $//')
  validate_slug_list "domain" "$DOMAINS"

  TMP_CONF=$(mktemp)
  cat > "$TMP_CONF" << EOF
[standards]
  project = $PROJECT_NAME
  domains = $DOMAINS

EOF

  for domain in $DOMAINS; do
    read -r -p "  Modules for '$domain' (e.g. api worker db): " MODULES
    MODULES=$(printf '%s' "$MODULES" | tr -s '[:space:]' ' ' | sed 's/^ //;s/ $//')
    validate_slug_list "module of '$domain'" "$MODULES"
    echo "  modules-$domain = $MODULES" >> "$TMP_CONF"
  done

  echo "" >> "$TMP_CONF"
  cat >> "$TMP_CONF" << 'EOF'
[effort]
  tracker = none    # none | gtm | watson

EOF
  mv "$TMP_CONF" "$CONF_TARGET"

  success ".cape/commit-standards.conf created"
else
  warn "$CONF_TARGET already exists — skipping"
fi

# ─── 2. Hooks ─────────────────────────────────────────────────────────────

info "Installing git hooks..."

mkdir -p "$HOOKS_DIR"
for hook in commit-msg prepare-commit-msg post-commit; do
  SRC="$STANDARDS_DIR/hooks/$hook"
  DST="$HOOKS_DIR/$hook"

  if [ ! -f "$SRC" ]; then
    warn "Hook $hook not found in $SRC — skipping"
    continue
  fi

  if [ -f "$DST" ] && [ "$FORCE" != "--force" ]; then
    warn "Hook $hook already exists. Use --force to overwrite it."
    continue
  fi

  cp "$SRC" "$DST"
  chmod +x "$DST"
  success "Hook $hook installed"
done

# ─── 3. .gitmessage ───────────────────────────────────────────────────────

GITMESSAGE_SRC="$STANDARDS_DIR/.gitmessage"
[ ! -f "$GITMESSAGE_SRC" ] && [ -f "$STANDARDS_DIR/gitmessage" ] && GITMESSAGE_SRC="$STANDARDS_DIR/gitmessage"
[ ! -f "$GITMESSAGE_SRC" ] && [ -f "$STANDARDS_DIR/../../../templates/v1.0/gitmessage" ] && GITMESSAGE_SRC="$STANDARDS_DIR/../../../templates/v1.0/gitmessage"
GITMESSAGE_DST="$REPO_ROOT/.gitmessage"

if [ -f "$GITMESSAGE_SRC" ]; then
  if [ ! -f "$GITMESSAGE_DST" ] || [ "$FORCE" = "--force" ]; then
    cp "$GITMESSAGE_SRC" "$GITMESSAGE_DST"
    success ".gitmessage installed"
  else
    warn ".gitmessage already exists — kept"
  fi
  set_git_config commit.template .gitmessage
elif [ -f "$GITMESSAGE_DST" ]; then
  set_git_config commit.template .gitmessage
else
  warn "gitmessage template not found — skipping"
fi

# ─── 4. Git aliases ───────────────────────────────────────────────────────

info "Configuring git aliases..."

# The per-type aliases filter the subject: --grep alone would also match body lines.
for type in fix feat refactor adapt; do
  set_git_config "alias.log-$type" "!f() { git log -E --grep='^${type}[(!:]' --pretty=tformat:'%h %s' \"\$@\" | grep -E '^[0-9a-f]+ ${type}[(!:]' || true; }; f"
done
set_git_config alias.log-breaking "log --oneline -E '--grep=^[a-z]+\\([^)]+\\)!:'"
set_git_config alias.log-ai     '!f() { git log --show-notes --pretty=tformat:"%H %s%n%B%n%N%n===END===" "$@" | awk '\''/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Author-mode|author-mode):[[:space:]]*(ai|pair|autonomous)/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=""; hit=0}'\''; }; f'
set_git_config alias.log-effort '!f() { git log --show-notes --pretty=tformat:"%H %ai %s%n%B%n%N%n===END===" "$@" | awk '\''/^[0-9a-f]{40} / && !hdr {hdr=$0} /^(Human-effort|human-effort):/ {hit=1} /^===END===$/ {if(hdr && hit) print hdr; hdr=""; hit=0}'\''; }; f'
set_git_config alias.last-notes "log -1 --show-notes"

# notes shown in the log by default
set_git_config notes.displayRef "refs/notes/*"

success "Aliases configured"

# ─── 5. pre-commit (if available) ────────────────────────────────────────

PRECOMMIT_CFG="$STANDARDS_DIR/.pre-commit-config.yaml"
[ ! -f "$PRECOMMIT_CFG" ] && [ -f "$STANDARDS_DIR/pre-commit-config.yaml" ] && PRECOMMIT_CFG="$STANDARDS_DIR/pre-commit-config.yaml"
[ ! -f "$PRECOMMIT_CFG" ] && [ -f "$STANDARDS_DIR/../../../templates/v1.0/pre-commit-config.yaml" ] && PRECOMMIT_CFG="$STANDARDS_DIR/../../../templates/v1.0/pre-commit-config.yaml"
if command -v pre-commit >/dev/null 2>&1; then
  if [ -f "$PRECOMMIT_CFG" ] && { [ ! -f "$REPO_ROOT/.pre-commit-config.yaml" ] || [ "$FORCE" = "--force" ]; }; then
    cp "$PRECOMMIT_CFG" "$REPO_ROOT/.pre-commit-config.yaml"
  fi
  if [ -f "$REPO_ROOT/.pre-commit-config.yaml" ]; then
    # The SHAPE hook is already installed; installing commit-msg through pre-commit too would run it twice.
    HOOK_TYPES="--hook-type pre-commit"
    grep -q "commit-msg-standards" "$REPO_ROOT/.pre-commit-config.yaml" || HOOK_TYPES="$HOOK_TYPES --hook-type commit-msg"
    if (cd "$REPO_ROOT" && pre-commit install $HOOK_TYPES); then
      success "pre-commit installed ($HOOK_TYPES)"
    else
      warn "pre-commit install failed — the SHAPE hooks remain installed"
    fi
  else
    warn "pre-commit-config.yaml template not found — skipping pre-commit installation"
  fi
else
  warn "pre-commit not found — skipping pre-commit installation"
fi

# ─── 6. gtm (optional) ────────────────────────────────────────────────────

if command -v gtm >/dev/null 2>&1; then
  EFFORT_TRACKER=$(git config -f "$CONF_TARGET" effort.tracker 2>/dev/null || echo "none")
  if [ "$EFFORT_TRACKER" = "none" ]; then
    read -p "  gtm detected. Turn on automatic effort tracking? (y/N): " USE_GTM
    if [ "$USE_GTM" = "y" ] || [ "$USE_GTM" = "Y" ]; then
      cd "$REPO_ROOT" && gtm init
      git config -f "$CONF_TARGET" effort.tracker gtm
      success "gtm initialized"
    fi
  fi
fi

# ─── 7. Claude Code slash commands ────────────────────────────────────────

CLAUDE_CMDS_SRC="$STANDARDS_DIR/.claude/commands"
[ ! -d "$CLAUDE_CMDS_SRC" ] && [ -d "$STANDARDS_DIR/claude-commands" ] && CLAUDE_CMDS_SRC="$STANDARDS_DIR/claude-commands"
[ ! -d "$CLAUDE_CMDS_SRC" ] && [ -d "$STANDARDS_DIR/../claude/commands" ] && CLAUDE_CMDS_SRC="$STANDARDS_DIR/../claude/commands"
CLAUDE_CMDS_DST="$REPO_ROOT/.claude/commands"

if [ -d "$CLAUDE_CMDS_SRC" ]; then
  mkdir -p "$CLAUDE_CMDS_DST"
  for cmd_file in "$CLAUDE_CMDS_SRC"/*.md; do
    fname=$(basename "$cmd_file")
    if [ ! -f "$CLAUDE_CMDS_DST/$fname" ] || [ "$FORCE" = "--force" ]; then
      cp "$cmd_file" "$CLAUDE_CMDS_DST/$fname"
      success "Slash command /$fname installed"
    fi
  done
fi

# ─── Summary ───────────────────────────────────────────────────────────────

echo ""
echo "╔══════════════════════════════════════════════╗"
echo "║     Setup complete                           ║"
echo "╚══════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "  1. Review .cape/commit-standards.conf with the project's domains"
echo "  2. Share git-standards/ in the repository (commit it)"
echo "  3. Each developer runs: bash git-standards/scripts/setup.sh"
echo "  4. For existing history: bash git-standards/scripts/classify-retroactive.sh"
echo ""
echo "Available aliases:"
echo "  git log-fix | git log-feat | git log-refactor | git log-adapt"
echo "  git log-breaking | git log-ai | git log-effort"
echo ""
