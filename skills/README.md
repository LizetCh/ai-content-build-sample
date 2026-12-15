# Skills

One skill per AI stage of `docs/workflow.md`. The stages marked "you decide" are deliberately not automated.

| Stage | Owner | Skill |
|---|---|---|
| Research | AI | `customer-research` |
| Brief | Human | none |
| Content plan | Human | none |
| Draft | AI | `content-draft` |
| Quality review | AI + script | `quality-review`, plus `scripts/check_cards.py` |
| Final design | Human | none |

## Planned next
- A runner that chains the AI stages and pauses at each "you decide" stage.
