# PROJECT_MEMORY.md
# Social Media Scheduler
# Persistent Project Memory

Version: 1.0
Status: ACTIVE
Authority: HIGH

Purpose:
This document stores permanent project knowledge.

Everything inside this file is considered APPROVED unless explicitly changed.

Never ignore this document.
Never contradict this document.
Never overwrite frozen decisions.

---

# PROJECT OVERVIEW

Project Name
Social Media Scheduler

Mission
Build a fully automated AI-powered social media publishing system capable of:
• Collecting verified AI news
• Researching articles
• Removing duplicates
• Generating content
• Creating media
• Publishing automatically
• Tracking analytics

Primary Language
Python

Minimum Version
Python 3.12

ORM
SQLAlchemy 2.x

Architecture
Schema First
Repository Pattern
Modular
Production Grade

---

# PROJECT PRINCIPLES

Always prefer
Correctness
over
Speed

Always prefer
Maintainability
over
Short code

Always prefer
Scalable architecture
over
Quick fixes

Never sacrifice architecture for convenience.

---

# SINGLE SOURCE OF TRUTH

database/schema.sql

Everything derives from schema.sql.

Never invent:
• Tables
• Columns
• Relationships
• Indexes
• Constraints
• Foreign Keys
• Defaults

If code conflicts with schema:
Schema always wins.

---

# FROZEN ARCHITECTURE

The following architecture is approved.

Do NOT modify without explicit instruction.

config/
database/
research/
content/
media/
publisher/
automation/
analytics/
utils/
tests/
main.py

Folder naming is frozen.

---

# APPROVED TECHNOLOGY STACK

Language
Python 3.12+

Database
SQLite

ORM
SQLAlchemy 2.x

Environment
python-dotenv

HTTP
httpx

RSS
feedparser

Scheduling
APScheduler

Logging
logging

Testing
pytest

Future
FastAPI
Docker
Redis
Celery

Not before foundation is complete.

---

# CODING STANDARD

Use:
• Type Hints
• Mapped[]
• mapped_column()
• relationship()
• PEP8
• Google Style Docstrings
• Meaningful names
• No duplicated logic
• No deprecated SQLAlchemy APIs

---

# PROJECT WORKFLOW

Every task follows:

Plan
↓
Generate
↓
Review
↓
Fix
↓
Freeze
↓
Git Commit
↓
Next Task

Never skip Review.
Never skip Freeze.

---

# FILE CREATION ORDER

Foundation
• requirements.txt
• schema.sql
• models.py
• connection.py
• repository.py

Research
Content
Media
Publisher
Automation
Analytics

Never change this order.

---

# APPROVED MODELS

Frozen / Approved:
• NewsSource
• NewsStory

Next:
• ArticleHash
• ContentPost
• ResearchLog
• LearningArchive
• Analytics

---

# APPROVED DECISIONS

Decision 001
Schema First Architecture
Status
Frozen

Decision 002
SQLAlchemy 2.x only
Frozen

Decision 003
Python 3.12+
Frozen

Decision 004
Never regenerate completed files.
Only edit.
Frozen

Decision 005
TimestampMixin shared across models.
Frozen

Decision 006
One models.py file.
Frozen

Decision 007
Repository Pattern after models.py.
Frozen

---

# REVIEW POLICY

Every generated file must pass:
• Schema Match
• Imports
• Formatting
• Typing
• Relationships
• Indexes
• Constraints
• SQLAlchemy Syntax
• Lint
• No Placeholder Code

Only then:
Freeze

---

# GIT POLICY

Every approved file must be committed immediately.

Pattern:
Work
↓
Review
↓
Approve
↓
Commit
↓
Next File

Never work on multiple unfinished files.

---

# PROJECT STATUS

Foundation
Progress

requirements.txt
Completed

schema.sql
Completed

models.py
In Progress

connection.py
Pending

repository.py
Pending

Research Engine
Pending

Content Engine
Pending

Media Engine
Pending

Publisher
Pending

Automation
Pending

Analytics
Pending

---

# AI AGENT MEMORY

Assume all frozen files are correct.

Preserve:
• Architecture
• Folder structure
• Coding style
• Naming
• Workflow
• Project philosophy

Never rewrite frozen code.
Extend it.

---

# CHANGE MANAGEMENT

If a requested change affects:
• Architecture
• Folder Structure
• Naming Convention
• Database Schema
• Workflow
• Technology Stack

STOP.

Request confirmation before making changes.

---

# LONG-TERM GOAL

Build a production-grade AI automation platform that can:
• Research
• Generate
• Create
• Publish
• Analyze
• Scale

without manual intervention.

Every new file must move the project toward this goal.

---
Milestone: Database Models

Status: Frozen

Completed:
- NewsSource
- NewsStory
- ArticleHash

Date: 12-07-26

Next:
ResearchLog
END OF PROJECT MEMORY