# CODING_STANDARDS.md

# Social Media Scheduler

## Engineering Coding Standards

Version: 1.0

Project Owner: Suraj

Purpose:

Define mandatory engineering standards for every file written in this project.

These standards apply to:

- Human Developers
- Gemini
- ChatGPT
- GitHub Copilot
- Claude
- Cursor
- VS Code AI
- Future AI Agents

Violation of these standards is considered a failed implementation.

---

# 1 ENGINEERING PRINCIPLES

Always follow

✔ SOLID

✔ DRY

✔ KISS

✔ YAGNI

✔ Separation of Concerns

✔ Composition over Inheritance

✔ Explicit is Better than Implicit

Never sacrifice maintainability for speed.

---

# 2 PROJECT STRUCTURE

Never create random folders.

Follow project architecture.

Example

project/

database/

agents/

scheduler/

publisher/

analytics/

content/

research/

utils/

tests/

docs/

config/

scripts/

Each module must have a single responsibility.

---

# 3 PYTHON VERSION

Required

Python 3.12+

Never generate legacy syntax.

Use modern typing.

Example

list[str]

dict[str, int]

str | None

Avoid typing.List

Avoid Optional

unless compatibility requires it.

---

# 4 IMPORT RULES

Standard Library

↓

Third Party

↓

Local Imports

Example

from datetime import datetime

import sqlalchemy

from database.models import NewsStory

Never use wildcard imports.

Never create circular imports.

---

# 5 NAMING RULES

Variables

snake_case

Functions

snake_case

Classes

PascalCase

Constants

UPPER_CASE

Private

_prefix

Never use meaningless names.

Bad

x

obj

tmp

Good

news_story

published_post

research_result

---

# 6 FUNCTION RULES

Each function should

Do one job

Be reusable

Be testable

Be small

Target

Less than 50 lines.

Large logic should be split.

---

# 7 TYPE HINTS

Every public function must include

Arguments

Return type

Example

def publish_post(
    story: NewsStory,
) -> PublishedPost:

No exceptions.

---

# 8 DOCSTRINGS

Every module

Every class

Every public function

Must contain docstrings.

Use Google Style.

Example

"""
Publish approved content to a platform.

Args:
    story:
        Approved story.

Returns:
    PublishedPost
"""

---

# 9 ERROR HANDLING

Never

except:

Always

except SpecificException

Log every unexpected error.

Raise meaningful exceptions.

---

# 10 LOGGING

Never use print()

Always use logging.

Levels

DEBUG

INFO

WARNING

ERROR

CRITICAL

Logs must explain

What happened

Why

Context

---

# 11 DATABASE RULES

Never execute raw SQL unless necessary.

Always use SQLAlchemy ORM.

Every relationship must define

Foreign Keys

Cascade Rules

Indexes

Unique Constraints

Type Hints

Never break migrations.

---

# 12 SQLALCHEMY STANDARDS

Every model must include

Primary Key

Indexes

Relationships

Type Hints

Docstrings

Timestamp fields

Use

Mapped[]

mapped_column()

relationship()

Avoid deprecated syntax.

---

# 13 API RULES

Validate every request.

Validate every response.

Never trust external APIs.

Retry transient failures.

Timeout every request.

Handle rate limits.

---

# 14 CONFIGURATION

Secrets must never exist in source code.

Always use

.env

Environment Variables

Configuration classes

Never hardcode

Passwords

API Keys

Tokens

URLs

---

# 15 TESTING

Every feature requires

Unit Tests

Integration Tests (when applicable)

Edge Cases

Failure Cases

Regression Tests

Minimum goal

90% coverage

---

# 16 PERFORMANCE

Avoid

Nested loops

Duplicate queries

Repeated API calls

Repeated object creation

Optimize

Indexes

Caching

Batch operations

Lazy loading

---

# 17 SECURITY

Validate

Input

Output

Files

URLs

JSON

Never expose

Secrets

Internal paths

Stack traces

Personal data

---

# 18 GIT STANDARDS

One feature

One branch

One purpose

Commit messages

Use Conventional Commits

Examples

feat(database): add NewsSource model

fix(test): repair SQLite smoke test

docs(workflow): update architecture guide

Never commit

Secrets

Database files

Temporary files

Cache

Virtual environments

---

# 19 DOCUMENTATION

Every major feature must update

PROJECT_MEMORY.md

WORKFLOW_MASTER.md

ARCHITECTURE_MASTER.md

DATABASE.md

If architecture changes,

documentation changes too.

---

# 20 AI CODE GENERATION RULES

Before generating code

Read

SYSTEM_PROMPT.md

PROJECT_MEMORY.md

WORKFLOW_MASTER.md

ARCHITECTURE_MASTER.md

DATABASE.md

AI_REVIEW_SYSTEM.md

PROMPT_LIBRARY.md

Then

Understand

Think

Plan

Implement

Review

Test

Document

Never skip these steps.

---

# 21 AI REVIEW CHECKLIST

Before returning code verify

✓ Architecture

✓ Database

✓ Naming

✓ Types

✓ Imports

✓ Tests

✓ Logging

✓ Security

✓ Performance

✓ Documentation

✓ Git Readiness

If any item fails,

fix it automatically.

---

# 22 DEFINITION OF DONE

A task is complete only if

✔ Code Compiles

✔ Tests Pass

✔ Lint Passes

✔ Documentation Updated

✔ No Architecture Violations

✔ Production Ready

✔ Review Passed

✔ Git Ready

Otherwise,

the task is NOT complete.

---

# 23 QUALITY SCORE

Every implementation should internally target

Architecture        100/100

Maintainability     100/100

Readability         100/100

Performance         100/100

Security            100/100

Scalability         100/100

Testing             100/100

Documentation       100/100

Overall Target

100/100

Never intentionally produce code below this standard.

---

END OF CODING STANDARDS