# WORKFLOW_MASTER.md

# AI SOCIAL MEDIA SCHEDULER
## Master Workflow & Engineering Guide

Version: 1.0
Status: Active
Owner: Suraj
Architecture: Modular
Current Milestone: Database Foundation

---

# 1. PROJECT VISION

Build a production-grade AI-powered Social Media Automation Platform that can:

- Research trusted AI news
- Verify news authenticity
- Remove duplicate stories
- Rank news intelligently
- Generate platform-specific content
- Schedule automatically
- Publish automatically
- Track analytics
- Learn from performance
- Improve future content

Current Platforms:

- Instagram
- X (Twitter)
- Facebook
- LinkedIn

Publishing:

- Automatic

Content:

- Short
- Long
- Platform-specific

---

# 2. PROJECT GOALS

Primary Goal

Completely automate AI News publishing.

Secondary Goals

- Zero duplicate news
- Clean architecture
- Production ready
- Easy maintenance
- Easy scaling

---

# 3. SOURCE OF TRUTH

Priority Order

1. schema.sql
2. WORKFLOW_MASTER.md
3. PROJECT_SUMMARY.md
4. ARCHITECTURE.md
5. PROJECT_MEMORY.md
6. CURRENT_TASK.md
7. REVIEW_CHECKLIST.md
8. Production Code
9. Tests

Never violate this hierarchy.

---

# 4. DEVELOPMENT ORDER

Database

↓

Research Engine

↓

Verification Engine

↓

Duplicate Detection

↓

Topic Ranking

↓

Content Generation

↓

Media Generation

↓

Scheduler

↓

Publisher

↓

Analytics

↓

Learning Engine

Never skip a stage.

---

# 5. CURRENT MILESTONE

Milestone 2.2

Database Foundation

Files

database/schema.sql

database/models.py

database/connection.py

tests/test_database.py

Only these files are active.

---

# 6. ENGINEERING RULES

Always

✔ Write production code

✔ Modular architecture

✔ Clean naming

✔ Small functions

✔ Strong typing

✔ SQLAlchemy 2.x style

✔ Python 3.12 compatible

✔ Testable

✔ Readable

Never

✘ Duplicate logic

✘ Hardcode values

✘ Ignore errors

✘ Massive files

✘ Random refactoring

✘ Hidden side effects

---

# 7. TASK EXECUTION FLOW

Every task must follow this order.

Step 1

Read:

WORKFLOW_MASTER.md

Step 2

Read:

PROJECT_SUMMARY.md

Step 3

Read:

PROJECT_MEMORY.md

Step 4

Read:

CURRENT_TASK.md

Step 5

Implement only requested file.

Step 6

Self Review

Step 7

Testing

Step 8

Freeze

Step 9

Commit

Step 10

Push

Never change unrelated files.

---

# 8. REVIEW CHECKLIST

Before approving any code ask:

Is code correct?

Is architecture clean?

Any duplicate logic?

Imports correct?

Typing correct?

Naming correct?

Performance acceptable?

Database safe?

Future scalable?

Production ready?

If any answer is NO

Stop.

Fix.

Review again.

---

# 9. DATABASE RULES

schema.sql

↓

models.py

↓

connection.py

↓

tests

Models must never conflict with schema.

Tests must validate production.

Tests must not hide bugs.

---

# 10. GIT WORKFLOW

Feature Branch

↓

Review

↓

Commit

↓

Push

↓

Merge

Commit Example

feat(database): complete ORM models

fix(database): repair smoke tests

test(database): add connection tests

---

# 11. TESTING RULES

Every module must include

Smoke Tests

Integration Tests

Failure Tests

Edge Cases

Never fake production behavior.

---

# 12. CODING STANDARDS

Python

PEP8

Type Hints

Docstrings

Small Functions

Meaningful Variables

No dead code

No commented code

No magic numbers

---

# 13. FILE FREEZE RULE

A file becomes Frozen when

Tests pass

Review passes

Architecture matches

No pending changes

After Freeze

Never modify unless required.

---

# 14. AI ASSISTANT RULES

Every AI must

Read workflow first

Understand architecture

Understand current milestone

Never guess

Never rewrite unrelated files

Think like a Senior Software Engineer

Not like a code generator.

---

# 15. CURRENT PLATFORM RULES

Platforms

Instagram

Facebook

LinkedIn

Twitter (X)

Nothing else.

Future platforms are disabled.

---

# 16. CONTENT RULES

Only AI News

Only trusted sources

No fake news

No rumors

No clickbait

No plagiarism

Platform optimized

---

# 17. FUTURE MODULES

Research

Verification

Content

Media

Scheduler

Publisher

Analytics

Learning

Notification

Dashboard

Admin Panel

API

---

# 18. PROJECT SUCCESS

The project is successful when

Research runs automatically

Content generated automatically

Publishing automatic

Analytics automatic

Learning automatic

No manual work required.

---

# 19. GOLDEN RULES

Think before coding.

Read before editing.

Review before freezing.

Test before commit.

Commit before push.

Never break approved code.

---

# 20. FINAL PRINCIPLE

Build Once.

Build Correctly.

Build For Scale.

Quality First.

Automation Forever.