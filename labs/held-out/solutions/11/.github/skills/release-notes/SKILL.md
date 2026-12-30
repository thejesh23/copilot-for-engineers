---
name: release-notes
description: Draft Waybill release notes from the commits since the last tag. Use when asked for release notes, a changelog entry, or "what changed since the last release".
---

# Release notes

1. Find the last release: `git describe --tags --abbrev=0`. If it reports no
   tag, there has been no release yet: say so, and use the whole history.
2. List what changed since: `git log --oneline LAST_TAG..HEAD`, or
   `git log --oneline` when there is no tag.
3. Group the changes under three headings, in this order: Fixed, Changed, Added.
4. Write each line for a depot manager, not a developer: what is different for them.
5. A price change is never a release note. Prices change by a new tariff file, announced by Finance.
6. Leave out refactors, test-only changes and anything with no visible effect.
7. Show the draft. Do not create a tag or a release.
