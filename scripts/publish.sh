#!/bin/sh
# Commit and push a change of the reader: sh scripts/publish.sh "message". Adds the files of the reader by name, never reports/ or a work file.
set -e
git add data/*.txt data/*.json sample scripts/*.py scripts/publish.sh docs/style.css docs/scans README.md BRIEF.md SAMPLE-COLLATION.md LICENSE CITATION.cff .gitignore .github
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git fetch -q origin
git rebase -q origin/main          # the build on GitHub commits the citation files
git push -q origin main
git log --oneline -1
