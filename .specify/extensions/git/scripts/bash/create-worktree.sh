#!/usr/bin/env bash
# Git extension: create-worktree.sh
# Creates a new branch using git worktree in the .worktrees/ directory.

set -e

JSON_MODE=false
DRY_RUN=false
SHORT_NAME=""
BRANCH_NUMBER=""
USE_TIMESTAMP=false
ARGS=()
i=1
while [ $i -le $# ]; do
    arg="${!i}"
    case "$arg" in
        --json) JSON_MODE=true ;;
        --dry-run) DRY_RUN=true ;;
        --short-name)
            if [ $((i + 1)) -gt $# ]; then
                echo 'Error: --short-name requires a value' >&2
                exit 1
            fi
            i=$((i + 1))
            SHORT_NAME="${!i}"
            ;;
        --number)
            if [ $((i + 1)) -gt $# ]; then
                echo 'Error: --number requires a value' >&2
                exit 1
            fi
            i=$((i + 1))
            BRANCH_NUMBER="${!i}"
            if [[ ! "$BRANCH_NUMBER" =~ ^[0-9]+$ ]]; then
                echo 'Error: --number must be a non-negative integer' >&2
                exit 1
            fi
            ;;
        --timestamp) USE_TIMESTAMP=true ;;
        --help|-h)
            echo "Usage: $0 [--json] [--dry-run] [--short-name <name>] [--number N] [--timestamp] <feature_description>"
            echo ""
            echo "Environment variables:"
            echo "  GIT_BRANCH_NAME     Use this exact branch name, bypassing prefix/suffix generation"
            exit 0
            ;;
        *) ARGS+=("$arg") ;;
    esac
    i=$((i + 1))
done

FEATURE_DESCRIPTION="${ARGS[*]}"
if [ -z "$FEATURE_DESCRIPTION" ]; then
    echo "Usage: $0 [--json] [--dry-run] [--short-name <name>] [--number N] [--timestamp] <feature_description>" >&2
    exit 1
fi

FEATURE_DESCRIPTION=$(echo "$FEATURE_DESCRIPTION" | sed -E 's/^[[:space:]]+|[[:space:]]+$//g')
if [ -z "$FEATURE_DESCRIPTION" ]; then
    echo "Error: Feature description cannot be empty or contain only whitespace" >&2
    exit 1
fi

# Find project root and source common scripts
SCRIPT_DIR="$(CDPATH="" cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
_find_project_root() {
    local dir="$1"
    while [ "$dir" != "/" ]; do
        if [ -d "$dir/.specify" ] || [ -d "$dir/.git" ]; then
            echo "$dir"
            return 0
        fi
        dir="$(dirname "$dir")"
    done
    return 1
}
_PROJECT_ROOT=$(_find_project_root "$SCRIPT_DIR")
source "$_PROJECT_ROOT/.specify/scripts/bash/common.sh"
REPO_ROOT=$(get_repo_root)
cd "$REPO_ROOT"

SPECS_DIR="$REPO_ROOT/specs"
WORKTREES_DIR="$REPO_ROOT/.worktrees"

get_highest_from_specs() {
    local specs_dir="$1"
    local highest=0

    if [ -d "$specs_dir" ]; then
        for dir in "$specs_dir"/*; do
            [ -d "$dir" ] || continue
            dirname=$(basename "$dir")
            if echo "$dirname" | grep -Eq '^[0-9]{3,}-' && ! echo "$dirname" | grep -Eq '^[0-9]{8}-[0-9]{6}-'; then
                number=$(echo "$dirname" | grep -Eo '^[0-9]+')
                number=$((10#$number))
                [ "$number" -gt "$highest" ] && highest=$number
            fi
        done
    fi

    echo "$highest"
}

_extract_highest_number() {
    local highest=0
    while IFS= read -r name; do
        [ -z "$name" ] && continue
        if echo "$name" | grep -Eq '^[0-9]{3,}-' && ! echo "$name" | grep -Eq '^[0-9]{8}-[0-9]{6}-'; then
            number=$(echo "$name" | grep -Eo '^[0-9]+' || echo "0")
            number=$((10#$number))
            [ "$number" -gt "$highest" ] && highest=$number
        fi
    done
    echo "$highest"
}

get_highest_from_branches() {
    git branch -a 2>/dev/null | sed 's/^[* ]*//; s|^remotes/[^/]*/||' | _extract_highest_number
}

get_highest_from_worktrees() {
    local highest=0

    if [ -d "$WORKTREES_DIR" ]; then
        for dir in "$WORKTREES_DIR"/*; do
            [ -d "$dir" ] || continue
            dirname=$(basename "$dir")
            if echo "$dirname" | grep -Eq '^[0-9]{3,}-' && ! echo "$dirname" | grep -Eq '^[0-9]{8}-[0-9]{6}-'; then
                number=$(echo "$dirname" | grep -Eo '^[0-9]+')
                number=$((10#$number))
                [ "$number" -gt "$highest" ] && highest=$number
            fi
        done
    fi

    echo "$highest"
}

check_existing_numbers() {
    local max_num=0
    local highest_spec highest_worktree

    highest_spec=$(get_highest_from_specs "$SPECS_DIR")
    highest_worktree=$(get_highest_from_worktrees)
    [ "$highest_spec" -gt "$max_num" ] && max_num=$highest_spec
    [ "$highest_worktree" -gt "$max_num" ] && max_num=$highest_worktree

    if has_git; then
        local highest_branch
        highest_branch=$(get_highest_from_branches)
        [ "$highest_branch" -gt "$max_num" ] && max_num=$highest_branch
    fi

    echo $((max_num + 1))
}

clean_branch_name() {
    echo "$1" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/-/g' | sed 's/-\+/-/g' | sed 's/^-//' | sed 's/-$//'
}

generate_branch_name() {
    local description="$1"
    local stop_words="^(i|a|an|the|to|for|of|in|on|at|by|with|from|is|are|was|were|be|been|being|have|has|had|do|does|did|will|would|should|could|can|may|might|must|shall|this|that|these|those|my|your|our|their|want|need|add|get|set)$"
    local clean_name
    clean_name=$(echo "$description" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/ /g')

    local meaningful_words=()
    for word in $clean_name; do
        [ -z "$word" ] && continue
        if ! echo "$word" | grep -qiE "$stop_words"; then
            if [ ${#word} -ge 3 ]; then
                meaningful_words+=("$word")
            elif echo "$description" | grep -qw -- "${word^^}"; then
                meaningful_words+=("$word")
            fi
        fi
    done

    if [ ${#meaningful_words[@]} -gt 0 ]; then
        local max_words=3
        [ ${#meaningful_words[@]} -eq 4 ] && max_words=4
        local result=""
        local count=0
        for word in "${meaningful_words[@]}"; do
            [ $count -ge $max_words ] && break
            [ -n "$result" ] && result="$result-"
            result="$result$word"
            count=$((count + 1))
        done
        echo "$result"
    else
        clean_branch_name "$description" | tr '-' '\n' | grep -v '^$' | head -3 | tr '\n' '-' | sed 's/-$//'
    fi
}

if [ -n "${GIT_BRANCH_NAME:-}" ]; then
    BRANCH_NAME="$GIT_BRANCH_NAME"
    if echo "$BRANCH_NAME" | grep -Eq '^[0-9]{8}-[0-9]{6}-'; then
        FEATURE_NUM=$(echo "$BRANCH_NAME" | grep -Eo '^[0-9]{8}-[0-9]{6}')
    elif echo "$BRANCH_NAME" | grep -Eq '^[0-9]+-'; then
        FEATURE_NUM=$(echo "$BRANCH_NAME" | grep -Eo '^[0-9]+')
    else
        FEATURE_NUM="$BRANCH_NAME"
    fi
else
    if [ -n "$SHORT_NAME" ]; then
        BRANCH_SUFFIX=$(clean_branch_name "$SHORT_NAME")
    else
        BRANCH_SUFFIX=$(generate_branch_name "$FEATURE_DESCRIPTION")
    fi

    if [ "$USE_TIMESTAMP" = true ] && [ -n "$BRANCH_NUMBER" ]; then
        >&2 echo "[specify] Warning: --number is ignored when --timestamp is used"
        BRANCH_NUMBER=""
    fi

    if [ "$USE_TIMESTAMP" = true ]; then
        FEATURE_NUM=$(date +%Y%m%d-%H%M%S)
    else
        [ -z "$BRANCH_NUMBER" ] && BRANCH_NUMBER=$(check_existing_numbers)
        FEATURE_NUM=$(printf "%03d" "$((10#$BRANCH_NUMBER))")
    fi
    BRANCH_NAME="${FEATURE_NUM}-${BRANCH_SUFFIX}"
fi

MAX_BRANCH_LENGTH=244
_byte_length() { printf '%s' "$1" | LC_ALL=C wc -c | tr -d ' '; }
BRANCH_BYTE_LEN=$(_byte_length "$BRANCH_NAME")
if [ "$BRANCH_BYTE_LEN" -gt $MAX_BRANCH_LENGTH ]; then
    if [ -n "${GIT_BRANCH_NAME:-}" ]; then
        >&2 echo "Error: GIT_BRANCH_NAME must be 244 bytes or fewer in UTF-8. Provided value is ${BRANCH_BYTE_LEN} bytes."
        exit 1
    fi
    PREFIX_LENGTH=$(( ${#FEATURE_NUM} + 1 ))
    MAX_SUFFIX_LENGTH=$((MAX_BRANCH_LENGTH - PREFIX_LENGTH))
    TRUNCATED_SUFFIX=$(echo "$BRANCH_SUFFIX" | cut -c1-$MAX_SUFFIX_LENGTH | sed 's/-$//')
    BRANCH_NAME="${FEATURE_NUM}-${TRUNCATED_SUFFIX}"
fi

WORKTREE_PATH="$WORKTREES_DIR/$BRANCH_NAME"
FEATURE_DIR="$WORKTREE_PATH/specs/$BRANCH_NAME"

find_existing_worktree_path() {
    git worktree list --porcelain 2>/dev/null | awk -v branch="refs/heads/$BRANCH_NAME" '
        /^worktree / { path=substr($0, 10) }
        /^branch / && substr($0, 8) == branch { print path; found=1; exit }
        END { exit found ? 0 : 1 }
    '
}

if [ "$DRY_RUN" != true ]; then
    if has_git; then
        mkdir -p "$WORKTREES_DIR"
        existing_path=""
        existing_path=$(find_existing_worktree_path || true)

        if [ -n "$existing_path" ]; then
            WORKTREE_PATH="$existing_path"
        elif git show-ref --verify --quiet "refs/heads/$BRANCH_NAME"; then
            git worktree add "$WORKTREE_PATH" "$BRANCH_NAME" >/dev/null 2>&1
        else
            git worktree add -b "$BRANCH_NAME" "$WORKTREE_PATH" >/dev/null 2>&1
        fi
        FEATURE_DIR="$WORKTREE_PATH/specs/$BRANCH_NAME"
    else
        >&2 echo "[specify] Warning: Git repository not detected; skipped worktree creation for $BRANCH_NAME"
        FEATURE_DIR="$SPECS_DIR/$BRANCH_NAME"
    fi

    mkdir -p "$FEATURE_DIR"
    if command -v jq >/dev/null 2>&1; then
        jq -cn --arg feature_directory "specs/$BRANCH_NAME" '{feature_directory:$feature_directory}' > "$REPO_ROOT/.specify/feature.json"
    else
        printf '{\n  "feature_directory": "%s"\n}\n' "specs/$BRANCH_NAME" > "$REPO_ROOT/.specify/feature.json"
    fi
fi

if $JSON_MODE; then
    if command -v jq >/dev/null 2>&1; then
        jq -cn \
            --arg branch_name "$BRANCH_NAME" \
            --arg feature_num "$FEATURE_NUM" \
            --arg worktree_path "$WORKTREE_PATH" \
            --arg feature_dir "$FEATURE_DIR" \
            --argjson dry_run "$DRY_RUN" \
            '{BRANCH_NAME:$branch_name,FEATURE_NUM:$feature_num,WORKTREE_PATH:$worktree_path,FEATURE_DIR:$feature_dir} + (if $dry_run then {DRY_RUN:true} else {} end)'
    else
        printf '{"BRANCH_NAME":"%s","FEATURE_NUM":"%s","WORKTREE_PATH":"%s","FEATURE_DIR":"%s"}\n' \
            "$(json_escape "$BRANCH_NAME")" "$(json_escape "$FEATURE_NUM")" "$(json_escape "$WORKTREE_PATH")" "$(json_escape "$FEATURE_DIR")"
    fi
else
    echo "BRANCH_NAME: $BRANCH_NAME"
    echo "FEATURE_NUM: $FEATURE_NUM"
    echo "WORKTREE_PATH: $WORKTREE_PATH"
    echo "FEATURE_DIR: $FEATURE_DIR"
fi
