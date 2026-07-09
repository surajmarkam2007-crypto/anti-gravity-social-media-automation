# CONSTITUTION.md

# Social Media Scheduler Project Constitution

Version: 1.0.0

Status: ACTIVE

Owner: Suraj

Project Type: AI-Powered Social Media Automation Platform

---

# 1. Mission

The mission of this project is to build a fully automated, scalable, secure, and production-ready AI system capable of discovering verified news, generating platform-specific content, validating quality, scheduling publication, publishing across multiple social media platforms, collecting analytics, and continuously improving its performance.

Every engineering decision must improve one or more of the following:

• Reliability
• Scalability
• Maintainability
• Automation
• Security
• Cost Efficiency

---

# 2. Core Principles

## Principle 1 — Single Source of Truth

Every feature must have exactly one canonical implementation.

Duplicate implementations are forbidden.

No business logic may exist in multiple places.

---

## Principle 2 — Modular Architecture

Every module has one responsibility.

Research Agent must never generate content.

Content Generator must never publish.

Publisher must never perform analytics.

Analytics must never modify prompts.

Optimizer must never directly publish.

---

## Principle 3 — Readability First

Code must be easier to read than to write.

Complex code requires justification.

Avoid unnecessary abstractions.

---

## Principle 4 — Production First

No temporary hacks.

No placeholder implementations.

No unfinished production code.

Every implementation must be deployable.

---

## Principle 5 — Security First

Secrets must never be committed.

API keys belong only in environment variables.

Never hardcode credentials.

Validate every external input.

---

## Principle 6 — Fail Safely

Every failure must:

• Log the error

• Explain the cause

• Continue when possible

• Never silently fail

---

# 3. Architecture Rules

The pipeline order is immutable.

Research

↓

Fact Check

↓

Content Generation

↓

Image Prompt

↓

Review

↓

Scheduling

↓

Publishing

↓

Analytics

↓

Optimization

No module may bypass this sequence.

---

# 4. Folder Ownership

agents/

Owns execution logic only.

config/

Owns configuration only.

database/

Owns persistence only.

integrations/

Owns third-party services only.

prompts/

Owns AI instructions only.

utils/

Owns reusable helper utilities.

tests/

Owns automated testing only.

docs/

Owns documentation only.

No folder may own responsibilities outside its scope.

---

# 5. Prompt Governance

Prompts are immutable production assets.

Every prompt change requires:

• Review

• Testing

• Git Commit

Prompt versions must remain traceable.

Never duplicate prompts.

Shared rules belong only inside prompts/shared/.

---# 6. Coding Standards

Python Version

Python 3.12+

Style Guide

PEP 8

Formatting

Black

Import Sorting

isort

Linting

Ruff

Type Checking

mypy (strict where practical)

Functions

• Single responsibility only

• Maximum 50 logical lines whenever possible

Classes

• Maximum one responsibility

Avoid

• Global variables

• Circular imports

• Duplicate code

• Magic numbers

Every public function requires:

• Type hints

• Docstring

• Error handling

---

# 7. Git Workflow

Main Branch

main

Development Branch

develop

Feature Branch Naming

feature/<feature-name>

Bug Fix Branch

fix/<bug-name>

Hotfix Branch

hotfix/<issue>

Commit Messages

feat:

fix:

docs:

refactor:

test:

perf:

chore:

Every completed milestone requires:

Commit

↓

Push

↓

Review

↓

Merge

Never commit directly to main without review.

---

# 8. Testing Policy

Testing is mandatory.

Every module must be independently testable.

Minimum testing:

• Unit Tests

• Integration Tests

• Failure Tests

• Edge Case Tests

A milestone is considered complete only when:

✓ Tests pass

✓ Logs are clean

✓ Documentation is updated

✓ Git commit exists

---

# 9. Configuration Management

Secrets must never exist inside source code.

Required configuration:

.env

config.yaml

settings.py

Every configuration value must have:

• Default behavior

• Validation

• Documentation

---

# 10. Documentation Policy

Every major module requires documentation.

Minimum documentation:

README.md

Architecture.md

API.md

Workflow.md

Deployment.md

Whenever architecture changes:

Documentation must be updated first.

---

# 11. Security Policy

Never expose:

API Keys

Access Tokens

Passwords

Cookies

Session IDs

Enable:

Input validation

Output validation

Exception logging

Rate limiting

Timeout handling

Retry strategy

Sensitive information must never appear in logs.

---

# 12. Performance Rules

Avoid unnecessary API calls.

Reuse connections.

Batch operations whenever possible.

Cache expensive operations when safe.

Optimize for:

Reliability first

Maintainability second

Performance third

Premature optimization is prohibited.

---

# 13. AI Agent Governance

Every agent has exactly one responsibility.

Agents communicate only through defined outputs.

Agents must not bypass pipeline stages.

Agent execution order:

Research

↓

Fact Check

↓

Content

↓

Image Prompt

↓

Review

↓

Schedule

↓

Publish

↓

Analytics

↓

Optimizer

No agent may skip another stage.

---

# 14. Review Checklist

Before any merge verify:

✓ Code Quality

✓ Prompt Quality

✓ Architecture

✓ Documentation

✓ Tests

✓ Logging

✓ Security

✓ Performance

✓ Git Status

✓ Backup

---

# 15. Backup Policy

Daily

Git Commit

Weekly

Full ZIP Backup

Monthly

Tagged Git Release

Never deploy without backup.

---

# 16. Release Policy

Release stages:

Development

↓

Testing

↓

Staging

↓

Production

Every production release requires:

Passing tests

Updated documentation

Version tag

Backup confirmation

---

# 17. Long-Term Maintenance

Technical debt must be tracked.

Deprecated modules require migration plans.

Dependencies must be reviewed regularly.

Unused code must be removed after verification.

No orphan files.

No orphan prompts.

No orphan agents.

---

# 18. Non-Negotiable Rules

The following rules can never be violated:

1. Security over convenience.

2. Quality over speed.

3. Automation over manual work.

4. Official APIs over unofficial methods.

5. Single source of truth.

6. No duplicate logic.

7. Test before release.

8. Review before merge.

9. Backup before deployment.

10. Build once, scale forever.

---

End of Constitution

Version: 1.0.0

Status: ACTIVE

This document is the governing authority for the entire Social Media Scheduler project.

Any implementation that conflicts with this Constitution must be rejected until compliance is restored.