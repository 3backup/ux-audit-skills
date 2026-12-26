# UX audit skills

Eleven agent skills for tracing a user task from the first screen to a confirmed outcome. Choose which parts to run, keep a record of the evidence, and turn the findings into design changes and acceptance tests.

**Example.** A booking report says 96 reservations. The export shows 96 clicks by 74 people. The confirmation count is unknown. The [offline workshop example](skills/ux-cro-audit/examples/course-booking/brief.md) gives your agent enough evidence to correct the claim and design the next check.

## Install

Open a project directory and run the [skills CLI](https://skills.sh/docs/cli). Install the collection for Codex and Claude Code, or select a single skill.

```sh
npx skills add 3backup/ux-audit-skills --skill '*' --agent codex claude-code
npx skills add 3backup/ux-audit-skills --skill ux-audit-review
```

Choose one command. The first installs the full set in your project. The second installs only the reviewer. To inspect the available skills first, use `npx skills add 3backup/ux-audit-skills --list`. Avoid global installation if you already use custom skills with these names.

## Start a review

Use `$ux-cro-audit` in Codex or `/ux-cro-audit` in Claude Code. All instructions, templates, examples and tool messages are in English. You can ask the agent to respond in your preferred language.

> Review the booking journey from choosing a class to confirming a seat. First recommend a numbered scope and wait for my selection. Use only the files I provide.

For a focused review, invoke the relevant skill directly.

| Skill | Question it answers |
|---|---|
| [ux-cro-audit](skills/ux-cro-audit/SKILL.md) | Which checks matter for this decision, and what is still unknown? |
| [ux-audit-research](skills/ux-audit-research/SKILL.md) | Does the evidence support the offer and its claims? |
| [ux-audit-journey](skills/ux-audit-journey/SKILL.md) | Where does a user lose context on mobile or desktop? |
| [ux-audit-benchmark](skills/ux-audit-benchmark/SKILL.md) | How do alternatives handle the same task? |
| [ux-audit-analytics](skills/ux-audit-analytics/SKILL.md) | Which measured steps account for the largest differences? |
| [ux-audit-behavior](skills/ux-audit-behavior/SKILL.md) | What do heatmaps and session signals actually support? |
| [ux-audit-accessibility](skills/ux-audit-accessibility/SKILL.md) | Which tasks have barriers, and what needs manual testing? |
| [ux-audit-figjam](skills/ux-audit-figjam/SKILL.md) | Can a reader trace a decision to its source? |
| [ux-audit-redesign](skills/ux-audit-redesign/SKILL.md) | Does the proposed design preserve required behavior? |
| [ux-audit-report](skills/ux-audit-report/SKILL.md) | What should the team change first and how will it know? |
| [ux-audit-review](skills/ux-audit-review/SKILL.md) | Which claims or links need correcting before handoff? |

## Try it offline

Give your agent the [property brief](skills/ux-cro-audit/examples/property-funnel/brief.md) and [three static views](skills/ux-cro-audit/examples/property-funnel/views.html). Ask it to trace the enquiry without submitting anything. Use the [test scenarios](skills/ux-cro-audit/examples/checks.md) to review the result after the exercise.

Run the closed-funnel calculator with Python 3 from a checkout. The sample should produce entry-to-click rates of 11.25% and 30%. Use one row per ordered step and comparable cohort, with no person identifiers. The first step has no previous step. Its previous-step fields and rates with a zero denominator show `n/d`. A missing count fails validation. The calculator still accepts the same four input fields. If you reuse earlier templates, map the screen and accessibility columns by position and check their new English headers and status labels.

```sh
python3 skills/ux-audit-analytics/scripts/funnel.py skills/ux-audit-analytics/assets/funnel.csv
```

The calculator’s tab-separated output uses English column labels in the original order. If a spreadsheet reads the previous labels, update its mapping before importing. Keep existing audit IDs and cross-references when migrating a report.

The optional [PDF check](skills/ux-audit-review/scripts/check_pdf.py) requires Python 3 and `pypdf`. It checks structure locally without requesting web links. Review rendered pages, link meaning and viewer access separately. Exit codes are 0 for no flagged issues, 1 for manual review and 2 for an incomplete check.

## Working with real projects

Use approved, redacted inputs. Store project reports and raw evidence outside the skill directories. Analytics, live browser checks and design edits depend on the tools and access you supply. With offline inputs, expect local analysis and plans for missing checks. A prototype alone cannot establish conversion lift.

The [WCAG matrix](skills/ux-audit-accessibility/assets/wcag22.csv) links to the [W3C criteria](https://www.w3.org/TR/WCAG22/). A partial sample cannot establish site-wide conformance.

## Related checks

- [Redesign coverage](https://github.com/3backup/redesign-coverage) compares required behavior across two versions.
- [Design evidence](https://github.com/3backup/product-review-tools/tree/main/packages/design-evidence) checks claims, feedback threads and form edits.

Run the offline checks from the repository root with `python3 -m unittest discover -s tests` (Python 3.9 or later).
