#!/usr/bin/env bash
# Push run outputs to GitHub every PUSH_EVERY seconds, on a separate branch.
#
#   GITHUB_TOKEN=...  bash tools/autopush.sh runs          # loop until killed
#   ONCE=1 GITHUB_TOKEN=... bash tools/autopush.sh runs   # push once and exit
#
# Results go to branch $RESULTS_BRANCH (default "results") under <RUN_NAME>/, so they never
# clash with the code on main. The token is passed to git only as an HTTP header for each
# command: it is never written to .git/config, a file, or the log.
# Use a fine-grained token limited to this one repository with "Contents: Read and write".
set -uo pipefail

RUN_DIR=$(cd "${1:-runs}" && pwd)
INTERVAL=${PUSH_EVERY:-120}
BRANCH=${RESULTS_BRANCH:-results}
RUN_NAME=${RUN_NAME:-run-$(date -u +%Y%m%d-%H%M)}
MAX_MB=${MAX_FILE_MB:-90}                       # GitHub rejects files over 100 MB
REPO=$(git rev-parse --show-toplevel)
WT="$REPO/.results-worktree"
: "${GITHUB_TOKEN:?Set GITHUB_TOKEN first (see README: Live results on GitHub)}"
AUTH=$(printf 'x-access-token:%s' "$GITHUB_TOKEN" | base64 | tr -d '\n')

g() {  # git with auth header and a fallback identity, never echoing the token
  git -c http.extraheader="AUTHORIZATION: basic $AUTH" \
      -c user.name="${GIT_NAME:-$(git config user.name || echo results-bot)}" \
      -c user.email="${GIT_EMAIL:-$(git config user.email || echo results-bot@users.noreply.github.com)}" "$@"
}

setup() {
  [ -d "$WT" ] && return
  if g -C "$REPO" ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
    g -C "$REPO" fetch -q origin "+refs/heads/$BRANCH:refs/remotes/origin/$BRANCH"
    git -C "$REPO" worktree add -q -B "$BRANCH" "$WT" "origin/$BRANCH"
  else
    git -C "$REPO" worktree add -q --detach "$WT"
    git -C "$WT" checkout -q --orphan "$BRANCH"
    git -C "$WT" rm -rfq . >/dev/null 2>&1 || true
    printf '# Results\n\nOne folder per run, pushed live by tools/autopush.sh.\n' > "$WT/README.md"
  fi
}

sync_once() {
  local dest="$WT/$RUN_NAME"
  mkdir -p "$dest"
  for d in per_prompt analysis paper; do
    [ -d "$RUN_DIR/$d" ] && mkdir -p "$dest/$d" && cp -r "$RUN_DIR/$d/." "$dest/$d/"
  done
  for f in traces.jsonl removal.jsonl; do
    if [ -f "$RUN_DIR/$f" ] && [ $(( $(stat -c %s "$RUN_DIR/$f") / 1048576 )) -lt "$MAX_MB" ]; then
      cp "$RUN_DIR/$f" "$dest/$f"
    fi
  done
  {
    echo "# $RUN_NAME"
    echo
    echo "Last update: $(date -u '+%Y-%m-%d %H:%M:%S UTC')"
    echo
    echo "| Stage | Progress |"
    echo "|---|---|"
    echo "| Prompts generated (step 1) | $( [ -f "$RUN_DIR/traces.jsonl" ] && wc -l < "$RUN_DIR/traces.jsonl" || echo running ) |"
    echo "| Per-prompt reports (step 2) | $(ls "$RUN_DIR/per_prompt" 2>/dev/null | grep -v '^README.md$' | grep -c '\.md$' | tr -d ' ') |"
    echo "| Instructiveness (step 3) | $( [ -f "$RUN_DIR/instructiveness.pt" ] && echo done || echo - ) |"
    echo "| Removal tests (step 4) | $( [ -f "$RUN_DIR/removal.jsonl" ] && wc -l < "$RUN_DIR/removal.jsonl" || echo - ) |"
    echo "| Figures (step 6) | $( [ -d "$RUN_DIR/paper" ] && echo done || echo - ) |"
    echo
    echo "Per-prompt reports: [per_prompt/README.md](per_prompt/README.md)"
  } > "$dest/STATUS.md"
  git -C "$WT" add -A
  if ! git -C "$WT" diff --cached --quiet; then
    g -C "$WT" commit -qm "$RUN_NAME: update $(date -u +%H:%M:%S)"
    if g -C "$WT" push -q origin "$BRANCH" 2>/dev/null; then
      echo "[autopush] $(date -u +%H:%M:%S) pushed to $BRANCH/$RUN_NAME"
    else
      echo "[autopush] $(date -u +%H:%M:%S) push failed (will retry next round)"
    fi
  fi
}

setup
if [ "${ONCE:-0}" = 1 ]; then sync_once; exit 0; fi
echo "[autopush] pushing $RUN_DIR to branch '$BRANCH', folder '$RUN_NAME', every ${INTERVAL}s"
while true; do sync_once; sleep "$INTERVAL"; done
