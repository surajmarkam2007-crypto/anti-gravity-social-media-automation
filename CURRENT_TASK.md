# CURRENT_TASK.md
# Social Media Scheduler — Active Development Task

Version: 1.0
Status: ACTIVE
Priority: HIGH

---

# CURRENT PHASE

Phase 1 — Foundation Layer

This phase must be completed before any Research Engine,
Content Engine, Media Engine, Publisher, or Automation code
is implemented.

No exceptions.

---

# CURRENT OBJECTIVE

Complete:
database/models.py

This file is the highest priority.

Do not create any new feature modules until this file is fully complete.

---

# CURRENT TARGET

Implement the remaining ORM models exactly according to
database/schema.sql.

Previously completed models must remain compatible.

Continue from the existing implementation.

Do NOT regenerate the entire file.

---

# COMPLETED

✓ requirements.txt
✓ Project Folder Structure
✓ database/schema.sql
✓ Base
✓ TimestampMixin
✓ NewsSource
✓ NewsStory

---

# ACTIVE TASK

Implement ONLY:
ArticleHash

Requirements:
• Match database/schema.sql exactly
• SQLAlchemy 2.x only
• Python 3.12+
• Use Mapped[]
• Use mapped_column()
• Preserve existing imports
• Preserve coding style
• Preserve formatting
• Preserve docstring style
• Preserve naming conventions
• Preserve relationships
• Do NOT modify NewsSource
• Do NOT modify NewsStory
• Do NOT modify TimestampMixin
• Do NOT modify Base

Only add the new model.

---

# AFTER ARTICLEHASH

Next implementation order:
1. ContentPost
2. ResearchLog
3. LearningArchive
4. Analytics (if defined in schema.sql)

Do NOT skip this order.

---

# EDIT POLICY

Default mode:
EDIT

Never REWRITE.

Allowed:
• Add missing model
• Fix schema mismatch
• Add required imports
• Relationship alignment

Forbidden:
• Refactor entire file
• Rename classes
• Rename columns
• Change architecture
• Change directory structure
• Change coding style
• Modify frozen code

---

# REVIEW CHECKLIST

Before returning code verify:
• schema.sql match
• Column names
• Data types
• Nullable
• Foreign Keys
• Relationships
• Indexes
• Constraints
• Imports
• SQLAlchemy 2.x syntax
• Type hints
• Formatting
• No placeholder code

---

# OUTPUT RULE

Return ONLY:
The complete ArticleHash model.

Nothing else.

No explanation.
No markdown.
No summary.
No comments outside the source code.

---

# DEFINITION OF DONE

ArticleHash is complete only if:
• Matches schema.sql exactly
• Integrates with NewsStory
• No lint errors
• No missing imports
• No placeholder code
• Ready for Git commit

After completion:
STOP.

Wait for the next task.

Do not continue automatically.

---

END OF CURRENT TASK