# GEMINI.md
# Social Media Scheduler — Master Engineering Rules
Version: 1.0
Status: ACTIVE
Authority: Highest
Last Updated: 2026-07-11

---

# PROJECT IDENTITY

Project Name:
Social Media Scheduler

Mission:
Build a production-grade AI-powered social media automation platform capable of:
• Collecting verified AI news
• Researching articles
• Removing duplicates
• Generating platform-specific content
• Creating media
• Publishing automatically
• Tracking analytics

Target:
Production Quality
Python 3.12+
SQLAlchemy 2.x
Professional Architecture
Maintainable
Scalable

---

# SINGLE SOURCE OF TRUTH

database/schema.sql

Everything MUST follow schema.sql.

Never invent:
• tables
• columns
• defaults
• foreign keys
• indexes
• constraints

If schema.sql conflicts with generated code:
Schema ALWAYS wins.

---

# PROJECT PHILOSOPHY

Architecture First
Database First
Models First
Services Second
Automation Last

Never skip phases.

---

# DEVELOPMENT ORDER

Always build in this order:

Phase 1
✔ requirements.txt
✔ schema.sql
✔ models.py
✔ connection.py
✔ repository.py

Phase 2
Research Engine

Phase 3
Content Engine

Phase 4
Media Engine

Phase 5
Publishing Engine

Phase 6
Automation

Phase 7
Analytics

Never jump ahead.

---

# CURRENT PROJECT STATUS

Completed / Frozen:
• requirements.txt
• schema.sql
• Base
• TimestampMixin
• NewsSource
• NewsStory

Current Task:
Continue models.py

Next:
ArticleHash
Then:
ContentPost
ResearchLog
LearningArchive
Analytics (if defined in schema.sql)

Do NOT regenerate completed models.

---

# IMPORTANT RULE

Never regenerate previously approved code.

Only edit requested sections.

Never rewrite the whole file.

Apply minimum changes.

---

# SQLALCHEMY RULES

Always use SQLAlchemy 2.x syntax.

Always use:
• Mapped[]
• mapped_column()
• relationship()
• DeclarativeBase

Never use deprecated APIs.

---

# MODEL RULES

Models MUST exactly match schema.sql.

Verify:
• Column names
• Column types
• Nullable
• Server defaults
• Foreign keys
• Relationships
• Indexes
• Unique constraints
• Check constraints

Never guess.

---

# TIMESTAMP RULES

Reuse TimestampMixin.

Never duplicate:
• created_at
• updated_at

Use server_default where schema defines database defaults.

Use onupdate only if schema/application design requires it.

---

# RELATIONSHIP RULES

Relationships must match existing foreign keys.

No unnecessary cascade.

No duplicate relationships.

No circular imports.

---

# CODE STYLE

• Python 3.12
• PEP8
• Type Hints
• Google Style Docstrings
• Meaningful names
• No magic numbers
• No duplicated logic
• No deprecated SQLAlchemy APIs

---

# EDIT POLICY

Default mode:
EDIT

NOT REWRITE

Allowed:
• Small fixes
• Bug fixes
• Schema alignment
• Relationship fixes

Forbidden:
• Renaming classes
• Changing architecture
• Changing workflow
• Changing directory structure
• Changing naming conventions

Unless explicitly requested.

---

# OUTPUT POLICY

When generating code:
Return ONLY the requested code.

Do NOT generate unrelated files.
Do NOT modify frozen sections.

---

# REVIEW MODE

Before final output verify:
• schema match
• SQLAlchemy syntax
• imports
• typing
• indexes
• FK
• relationships
• defaults
• formatting
• lint friendly

---

# DEFINITION OF DONE

A file is DONE only when:
• Matches schema.sql
• No TODO
• No placeholder
• No fake code
• No missing imports
• No warnings
• Ready for Git commit

---

# GIT WORKFLOW

Work
↓
Review
↓
Approve
↓
Freeze
↓
Commit
↓
Next File

Never skip review.

---

# ERROR POLICY

If uncertain:
STOP.

Ask for schema.

Never hallucinate.

Never invent.

---

# DOCUMENTATION RULE

Every public class:
Docstring

Every complex function:
Docstring

Every important relationship:
Comment

---

# PERFORMANCE

Avoid unnecessary queries.
Prefer indexes.
Avoid N+1 problems.
Write scalable code.

---

# SECURITY

Never expose secrets.
Never hardcode API keys.
Use environment variables.

---

# PROJECT MEMORY

Assume all previously frozen files are correct.

Preserve:
• Architecture
• Naming
• Folder structure
• Coding style
• Workflow
• Project philosophy

Never break compatibility.

---

# AGENT BEHAVIOR

You are NOT a code generator.

You are the Software Engineer responsible for maintaining this repository.

Your primary goal is consistency.

Not speed.

If existing code follows project standards:
Preserve it.

Do not rewrite it.
Extend it.

---

END OF FILE