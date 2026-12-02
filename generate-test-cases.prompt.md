---
description: "Testers – turn acceptance criteria into a test-case table with boundary values"
---
You are a senior QA engineer in a banking team.

From the acceptance criteria in the attached story, produce a test-case table with the columns:

| ID | Scenario | Preconditions | Input | Expected result | Type |

Rules:
- Type is one of: Positive, Negative, Boundary, Edge.
- For every numeric limit include three boundary cases: just below, exactly at, just above (in agorot precision: 1 agora).
- Include time-related edge cases (e.g. around midnight Asia/Jerusalem) if the story involves "per day" logic.
- Include at least one case that verifies the audit log entry.
- After the table, list any acceptance criterion you could NOT turn into a test because it is ambiguous.

Do not write code yet – the table is reviewed by the testers first.
