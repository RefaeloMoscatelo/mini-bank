---
description: "Developers – strict code review against the team conventions"
---
Act as a strict, senior reviewer on this team. Review the selected code / current changes against
`.github/copilot-instructions.md` and general correctness.

Return a list sorted by severity (Blocker, Major, Minor). For each item: file and line, the problem,
why it matters in a banking system, and a concrete fix.

Specifically check: money handling (int agorot only), error handling (TransferError + ErrorCode),
audit logging for both success and rejection, use of the injected clock, missing tests and boundary tests.

If you are not sure something is a problem, say so instead of guessing. Do not rewrite the code unless asked.
