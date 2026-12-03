#!/usr/bin/env bash
# One alert per outage instead of one email per failed run.
#   alert.sh fail  -> if this run AND the previous run of this workflow both failed,
#                     open a "<workflow> is failing" issue (only if none is open yet).
#   alert.sh ok    -> close that issue, if open, with a "recovered" comment.
# Uses the job's GITHUB_TOKEN (needs `issues: write`). Never fails the job.
set -u
mode="$1"
repo="$GITHUB_REPOSITORY"
title="Alert: ${GITHUB_WORKFLOW} is failing"
run_url="$GITHUB_SERVER_URL/$repo/actions/runs/$GITHUB_RUN_ID"

open_issue=$(gh api "repos/$repo/issues?state=open&per_page=100" \
  --jq "[.[] | select(.pull_request == null and .title == \"$title\") | .number][0] // empty" 2>/dev/null || true)

if [ "$mode" = ok ]; then
  if [ -n "$open_issue" ]; then
    gh api -X POST "repos/$repo/issues/$open_issue/comments" -f body="Recovered: $run_url succeeded." >/dev/null || true
    gh api -X PATCH "repos/$repo/issues/$open_issue" -f state=closed >/dev/null || true
    echo "closed alert issue #$open_issue"
  fi
  exit 0
fi

[ -n "$open_issue" ] && { echo "alert issue #$open_issue already open"; exit 0; }

# Previous completed run of this workflow on the same branch (skip this run).
prev=$(gh api "repos/$repo/actions/workflows/$(basename "${GITHUB_WORKFLOW_REF%@*}")/runs?branch=$GITHUB_REF_NAME&status=completed&per_page=5" \
  --jq "[.workflow_runs[] | select(.id != $GITHUB_RUN_ID) | .conclusion][0] // empty" 2>/dev/null || true)
if [ "$prev" != failure ]; then
  echo "first failure in a row (previous run: ${prev:-none}); no alert yet"
  exit 0
fi

body="Two runs of **${GITHUB_WORKFLOW}** in a row have failed. Latest: $run_url

This issue stays open (no more emails) until a run succeeds, then it closes itself.

Note: if GitHub refuses to start runs at all (for example the free Actions minutes are used up), no step runs and this issue can't open. Check the Actions tab if data stops arriving."
gh api -X POST "repos/$repo/issues" -f title="$title" -f body="$body" --jq '"opened alert issue #\(.number)"' || true
exit 0
