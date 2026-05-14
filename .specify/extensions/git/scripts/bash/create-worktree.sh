#!/usr/bin/env bash
# Git extension: create-worktree.sh
# Creates a new branch using git worktree in the .worktrees/ directory.
# Adapted from create-new-feature.sh to support worktree workflow.

set -e

JSON_MODE=false
SHORT_NAME=""
BRANCH_NUMBER=""
USE_TIMESTAMP=false
ARGS=()
i=1
while [ $i -le $# ]; do
    arg="${!i}"
    case "$arg" in
        --json) JSON_MODE=true ;;
        --short-name)
            i=$((i + 1))
            SHORT_NAME="${!i}"
            ;;
        --number)
            i=$((i + 1))
            BRANCH_NUMBER="${!i}"
            ;;
        --timestamp) USE_TIMESTAMP=true ;;
        *) ARGS+=("$arg") ;;
    esac
    i=$((i + 1))
done

FEATURE_DESCRIPTION="${ARGS[*]}"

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

# Reuse branch name generation logic (simplified here but compatible)
clean_branch_name() {
    echo "$1" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/-/g' | sed 's/-\+/-/g' | sed 's/^-//' | sed 's/-$//'
}

# Determine FEATURE_NUM and BRANCH_NAME
if [ "$USE_TIMESTAMP" = true ]; then
    FEATURE_NUM=$(date +%Y%m%d-%H%M%S)
else
    # Simple sequential logic if not provided
    if [ -z "$BRANCH_NUMBER" ]; then
        # Try to find the highest number in .worktrees/ or branches
        highest=0
        for d in .worktrees/*; do
            if [ -d "$d" ]; then
                base=$(basename "$d")
                if [[ "$base" =~ ^([0-9]+)- ]]; then
                    num=$((10#${BASH_REMATCH[1]}))
                    [ "$num" -gt "$highest" ] && highest=$num
                fi
            fi
        done
        BRANCH_NUMBER=$((highest + 1))
    fi
    FEATURE_NUM=$(printf "%03d" "$((10#$BRANCH_NUMBER))")
fi

if [ -n "$SHORT_NAME" ]; then
    BRANCH_SUFFIX=$(clean_branch_name "$SHORT_NAME")
else
    BRANCH_SUFFIX=$(clean_branch_name "$FEATURE_DESCRIPTION" | cut -d'-' -f1-3)
fi

BRANCH_NAME="${FEATURE_NUM}-${BRANCH_SUFFIX}"
WORKTREE_PATH=".worktrees/$BRANCH_NAME"

# Create the worktree
if [ ! -d ".worktrees" ]; then
    mkdir -p .worktrees
fi

git worktree add -b "$BRANCH_NAME" "$WORKTREE_PATH" > /dev/null 2>&1

if $JSON_MODE; then
    printf '{"BRANCH_NAME":"%s","FEATURE_NUM":"%s","WORKTREE_PATH":"%s"}\n' "$BRANCH_NAME" "$FEATURE_NUM" "$WORKTREE_PATH"
else
    echo "BRANCH_NAME: $BRANCH_NAME"
    echo "FEATURE_NUM: $FEATURE_NUM"
    echo "WORKTREE_PATH: $WORKTREE_PATH"
fi
