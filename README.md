# mini-bank – GitHub Copilot workshop demo

A tiny transfer service used to walk one user story (daily transfer limit)
from analyst → developer → tester with GitHub Copilot.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pytest
pytest            # 6 tests should pass
```
On Windows, also `pip install tzdata` (needed for the Asia/Jerusalem time zone).

## What's inside
| Path | Purpose |
| --- | --- |
| `.github/copilot-instructions.md` | Team conventions – loaded automatically by Copilot Chat / Agent |
| `.github/prompts/*.prompt.md` | Reusable prompts per role, run in Chat with `/refine-story`, `/generate-test-cases`, `/review-code` |
| `docs/stories/daily-limit.md` | The (deliberately vague) user story |
| `bank/` | Transfer service: int agorot, `TransferError` + `ErrorCode`, `audit.log_event`, injected `clock` |
| `tests/` | pytest + `fake_clock` / `audit_log` fixtures |
| `demo/prompts.md` | Backup copy of every demo prompt |

If prompt files don't show up after typing `/`, check that the VS Code setting for prompt files is enabled and that you are on a recent VS Code + Copilot Chat.
