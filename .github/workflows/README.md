# Profile automation

One workflow lives in the special profile repository `erfzrezr/erfzrezr`. It only maintains the
presentation of the profile README. It does not build or test code.

The README's figures are SVG files in `assets/`. They come from a generator that is kept out of this
repository, so do not edit them by hand: the next build overwrites the change. The workflow does not
write them, with one exception: it refreshes the data in the two files of the contribution chart,
`contrib-dark.svg` and `contrib-light.svg`.

It declares an explicit least-privilege `permissions:` block and a `concurrency:` group, and its one
action is pinned to a version tag.

| Workflow | Trigger | Needs | Writes | State |
|---|---|---|---|---|
| `update-readme.yml` | daily cron `23 22 * * *`, manual | built-in `GITHUB_TOKEN` | `README.md`, `assets/contrib-dark.svg`, `assets/contrib-light.svg` | active: `README.md` ships both `LAST_UPDATED` markers, so the first run stamps a date |

## update-readme.yml

Stamps a date into the profile README between two marker comments, then refreshes the contribution
chart. Both go into one commit. Self-contained: `actions/checkout`, shell steps and one Python script
from this folder. No third-party action, no secret.

The README must contain both markers, each alone on its own line:

```
<!-- LAST_UPDATED:START -->
<sub>Last updated: 2026-01-01</sub>
<!-- LAST_UPDATED:END -->
```

The profile `README.md` in this build ships both markers, each exactly once and each on
its own line, so the first run stamps a date. The guards below cover the case where a
marker is later removed, duplicated, or reordered by an edit to the README: the stamp
step then logs a warning and leaves `README.md` alone. The chart is still refreshed.

Behaviour:

- The stamp step logs a warning and succeeds without modifying `README.md` when that file
  is absent, when either marker is missing, when both markers share one
  line, when either marker appears more than once, or when the end marker precedes
  the start marker. Each of those cases would otherwise let the rewrite delete real
  content, so the step refuses instead of guessing.
- The stamp has day granularity, so a second run on the same UTC day produces a
  byte-identical file. If the chart has not changed either, nothing is staged and the
  job skips the commit. It never creates an empty commit.
- The rewritten file is checked for both markers before it replaces `README.md`. If
  either is missing the original is left untouched and the job fails loudly.
- It pushes normally. No force push, no rebase over anyone else's commit. If a
  human pushed in the same instant, the push fails and the next run stamps it.
- `permissions:` is `contents: write` and nothing else, which is the minimum needed
  to commit these files back to this repository.

## update_chart.py

Reads the account's contribution calendar from GitHub's GraphQL API and redraws the squares, the
month names, the figures and the marker on the most recent day. Python standard library only.

- It rewrites only what sits between its marker comments in the two SVG files
  (`<!--CELLS-->`, `<!--WIDE-->`, `<!--PHONE-->` and their closing pairs). If a marker is missing or
  repeated it changes nothing.
- It checks the dates, counts and levels it receives, and writes only numbers, dates and month names
  worked out from them. No text from the API is copied into a file.
- If it fails, the chart keeps its last good data and the stamp is still committed, but the run is
  marked as failed so that it gets noticed. The date on the chart is the last day it covers.
- `python3 update_chart.py --selftest` runs its checks without the network.

## Left out on purpose

- **Statistics cards and contribution widgets from other sites.** They load from third-party hosts. The
  one contribution chart in the README is drawn here, from GitHub's own calendar.
- **Badges and icon sets.** They load from third-party hosts and only repeat names the README already
  gives as text.
- **Scheduled dependency or code scanning.** The only code here is one short
  script that uses the Python standard library, so there are no dependencies to scan.
