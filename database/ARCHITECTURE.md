# ARCHITECTURE.md

# Social Media Scheduler
## System Architecture Document

Version: 1.0

Status:
Production

Architecture Style:
Schema First
Modular
Layered
AI-Driven
Repository Pattern

Author:
Anti Gravity Engineering

Last Updated:
2026-07-11

---

# 1. PURPOSE

This document defines the complete technical architecture of the Social Media Scheduler.

It serves as the single reference for:

- Developers
- AI Agents
- Future Contributors
- Documentation
- Project Maintenance

Every module implemented in this repository must follow this architecture.

---

# 2. PROJECT VISION

The goal of this project is to build a fully automated AI-powered social media publishing system.

The platform will:

• Collect AI news

↓

• Validate information

↓

• Remove duplicates

↓

• Research articles

↓

• Generate platform-specific content

↓

• Generate media

↓

• Publish automatically

↓

• Track performance

↓

• Learn from historical data

Everything must work with minimal human intervention.

---

# 3. CORE DESIGN PRINCIPLES

The architecture follows these principles.

## 3.1 Schema First

database/schema.sql

is the only source of truth.

Everything else is generated from it.

Never change code without checking schema.sql.

---

## 3.2 Modular Design

Every feature lives inside its own module.

No business logic should leak across modules.

---

## 3.3 Repository Pattern

Database access

↓

Repository

↓

Service

↓

Business Logic

↓

Automation

No direct SQL should exist outside repository layer.

---

## 3.4 Single Responsibility

Every file has one responsibility.

Every module has one responsibility.

Every class has one responsibility.

---

## 3.5 AI First

The system is designed around AI Agents.

Every major component should eventually become autonomous.

---

# 4. HIGH LEVEL SYSTEM FLOW

Internet

↓

News Sources

↓

Research Engine

↓

Database

↓

Content Engine

↓

Media Engine

↓

Publisher

↓

Analytics

↓

Learning Archive

---

# 5. COMPLETE PROJECT STRUCTURE

```
social-media-scheduler/

│
├── GEMINI.md
├── PROJECT_MEMORY.md
├── CURRENT_TASK.md
├── REVIEW_CHECKLIST.md
├── ARCHITECTURE.md
│
├── requirements.txt
├── .env
├── main.py
│
├── config/
│
├── database/
│
├── research/
│
├── content/
│
├── media/
│
├── publisher/
│
├── automation/
│
├── analytics/
│
├── utils/
│
└── tests/
```

Folder names are frozen.

---

# 6. FOLDER RESPONSIBILITIES

## config/

Stores

• Settings

• Environment Loader

• Constants

• Configuration

No business logic.

---

## database/

Responsible for

• schema.sql

• models.py

• connection.py

• repository.py

Nothing else.

---

## research/

Responsible for

• RSS Reader

• News Fetching

• Source Validation

• Duplicate Detection

• AI Research

---

## content/

Responsible for

• Caption Generation

• Hashtag Generation

• Platform Formatting

• CTA Generation

---

## media/

Responsible for

• Image Generation

• Thumbnail

• Video

• Audio

• Subtitle

---

## publisher/

Responsible for

Publishing content.

Instagram

Facebook

X

LinkedIn

Telegram

Future:

YouTube

---

## automation/

Responsible for

Schedulers

Retry Logic

Queue

Workflow

Cron Jobs

Background Tasks

---

## analytics/

Responsible for

Performance

Reports

Insights

Metrics

Historical Analysis

---

## utils/

Shared utilities.

Logger

Helpers

Validators

Common functions

---

## tests/

Unit Tests

Integration Tests

Future regression tests.

---

# 7. DATABASE LAYER

The database layer is the foundation.

Everything depends on it.

Flow

schema.sql

↓

models.py

↓

connection.py

↓

repository.py

↓

Services

Never bypass this flow.

---

# 8. CURRENT DATABASE MODELS

Completed

✓ NewsSource

✓ NewsStory

Pending

• ArticleHash

• ContentPost

• ResearchLog

• LearningArchive

Future

• Analytics

Only schema.sql defines the final structure.

---

# 9. DEVELOPMENT ORDER

The repository must always be built in this sequence.

Phase 1

requirements.txt

↓

schema.sql

↓

models.py

↓

connection.py

↓

repository.py

Phase 2

Research Engine

Phase 3

Content Engine

Phase 4

Media Engine

Phase 5

Publisher

Phase 6

Automation

Phase 7

Analytics

Never skip phases.

---

# 10. CODING STANDARDS

Python

3.12+

ORM

SQLAlchemy 2.x

Formatting

PEP8

Typing

Mandatory

Mapped[]

mapped_column()

relationship()

Google Style Docstrings

No deprecated APIs.

---

# 11. ARCHITECTURE RULES

Always

✓ Schema First

✓ Modular

✓ Repository Pattern

✓ Production Ready

✓ Scalable

✓ AI Friendly

Never

✗ Hardcode values

✗ Duplicate logic

✗ Rewrite frozen modules

✗ Break compatibility

✗ Ignore schema.sql

---

END OF PART 1
# ======================================================================
# ARCHITECTURE.md
# Part 2 of 2
# Social Media Scheduler
# Production Architecture
# ======================================================================

---

# 11. CONTENT GENERATION PIPELINE

The Content Engine converts verified NewsStory records into
platform-ready content.

Content generation is performed only after:

✓ Research Completed
✓ AI Verification Completed
✓ Duplicate Check Passed
✓ Story Approved

Pipeline

NewsStory
        │
        ▼
Research Summary
        │
        ▼
Prompt Builder
        │
        ▼
LLM
        │
        ▼
Content Validation
        │
        ▼
Platform Formatter
        │
        ▼
ContentPost

Platforms

• Instagram

• Facebook

• X (Twitter)

• LinkedIn

• Threads

• Telegram

Every generated post belongs to exactly one NewsStory.

---

# 12. MEDIA GENERATION PIPELINE

The Media Engine creates visual assets after content generation.

Pipeline

ContentPost
      │
      ▼
Media Prompt Generator
      │
      ▼
Image Generator
      │
      ▼
Quality Check
      │
      ▼
MediaAsset

Future

Video Generator

Voice Generator

Caption Renderer

Thumbnail Generator

---

# 13. PUBLISHING PIPELINE

Publishing happens only after all validations pass.

Pipeline

ContentPost
      │
      ▼
Publishing Queue
      │
      ▼
Platform API
      │
      ▼
Success
      │
      ▼
Analytics

Failed Publish

↓

Retry Queue

↓

Maximum Retry Limit

↓

Manual Review

---

# 14. AUTOMATION ENGINE

Automation runs continuously.

Scheduler

↓

RSS Polling

↓

Research

↓

AI Validation

↓

Deduplication

↓

Content Generation

↓

Media Generation

↓

Publishing

↓

Analytics

Automation is modular.

Each stage must be restartable independently.

---

# 15. ERROR HANDLING

Every module must fail independently.

Never crash the entire application.

Strategy

Try

↓

Log

↓

Retry

↓

Fallback

↓

Mark Failed

↓

Continue Remaining Jobs

No exception should terminate the scheduler.

---

# 16. LOGGING

Every important action must be logged.

Examples

Application Start

Database Connected

RSS Poll Started

Article Saved

Duplicate Found

Content Generated

Media Generated

Publishing Started

Publishing Success

Publishing Failed

Retry Started

Scheduler Stopped

Log Levels

DEBUG

INFO

WARNING

ERROR

CRITICAL

---

# 17. CONFIGURATION

Configuration must never be hardcoded.

Environment Variables

DATABASE_URL

OPENAI_API_KEY

GEMINI_API_KEY

ANTHROPIC_API_KEY

INSTAGRAM_TOKEN

FACEBOOK_TOKEN

TWITTER_TOKEN

LINKEDIN_TOKEN

TELEGRAM_TOKEN

All secrets remain outside source code.

---

# 18. SECURITY

Never commit

API Keys

Passwords

Tokens

Cookies

Secrets

Use

.env

Never expose secrets inside logs.

---

# 19. PERFORMANCE

Rules

Avoid duplicated database queries.

Reuse database sessions.

Prefer indexes.

Batch processing where possible.

Never load unnecessary rows.

Design for scalability.

---

# 20. TESTING STRATEGY

Every module should have tests.

Structure

tests/

database/

research/

content/

media/

publisher/

automation/

Minimum

Unit Tests

Integration Tests

Future

End-to-End Tests

---

# 21. GIT WORKFLOW

Development Flow

Task

↓

Generate Code

↓

Review

↓

Fix

↓

Approve

↓

Freeze

↓

Git Commit

↓

Next Task

Never commit unfinished code.

---

# 22. FILE COMPLETION POLICY

A file is complete only if

✓ Matches schema.sql

✓ Matches architecture

✓ Uses SQLAlchemy 2.x

✓ Passes review

✓ No placeholder

✓ No TODO

✓ Ready for production

Only then

Freeze

Git Commit

Next File

---

# 23. CHANGE MANAGEMENT

Changes affecting

Architecture

Database

Folder Structure

Naming Convention

Workflow

Technology Stack

require explicit approval.

Minor bug fixes do not.

---

# 24. FUTURE ROADMAP

Version 1

SQLite

RSS Research

Content Generation

Image Generation

Publishing

Version 2

FastAPI

Dashboard

User Accounts

Scheduling UI

Version 3

Redis

Celery

Docker

Monitoring

Caching

Version 4

Multi-Workspace

Team Collaboration

Role Permissions

Enterprise Deployment

---

# 25. ARCHITECTURE DECISIONS

ADR-001

Schema First

Status

Approved

ADR-002

Repository Pattern

Approved

ADR-003

SQLAlchemy 2.x

Approved

ADR-004

Python 3.12+

Approved

ADR-005

Single models.py

Approved

ADR-006

Shared TimestampMixin

Approved

ADR-007

Modular Architecture

Approved

---

# 26. AI AGENT RESPONSIBILITIES

Gemini

Primary Code Generation

ChatGPT

Architecture Review

Code Review

Workflow Validation

Design Decisions

Future

Specialized agents may generate

Research

Media

Automation

Analytics

while preserving this architecture.

---

# 27. PROJECT END GOAL

Build a production-grade AI-powered Social Media Scheduler capable of:

✓ Researching AI news

✓ Validating information

✓ Removing duplicates

✓ Generating platform-specific content

✓ Creating media

✓ Publishing automatically

✓ Tracking analytics

✓ Scaling from a single developer project to an enterprise platform

Every future file must move the project toward this goal.

---

END OF ARCHITECTURE.md