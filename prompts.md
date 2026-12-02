# Demo prompts – backup for copy/paste

## Stage 1 – Analyst (Ask mode)
/refine-story  #file:docs/stories/daily-limit.md

Follow-up after agreeing on answers with the room:
Update docs/stories/daily-limit.md: replace "To be refined" with the final Gherkin acceptance criteria,
using these decisions: <calendar day Asia/Jerusalem | exactly 20,000 allowed | rejected transfers don't count | ...>

## Stage 2 – Developer (Agent mode)
Implement the user story (#file:docs/stories/daily-limit.md) according to its acceptance criteria.
Follow the team conventions. When done, run the existing tests and fix anything you broke.

Skeptic follow-up (optional):
/review-code

## Stage 3 – Tester
/generate-test-cases  #file:docs/stories/daily-limit.md

Then (Agent mode):
Convert the test-case table into pytest tests in tests/test_daily_limit.py.
Use the fake_clock and audit_log fixtures. Run the tests.

## Without instructions (to create demo/before.diff tonight)
Rename .github/copilot-instructions.md -> .github/_copilot-instructions.md, run the Stage 2 prompt in a NEW chat,
then: git diff > demo/before.diff && git checkout . && rename the file back.
