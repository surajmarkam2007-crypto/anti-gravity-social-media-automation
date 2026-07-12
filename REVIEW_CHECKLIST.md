# REVIEW_CHECKLIST.md
# Social Media Scheduler
# Production Code Review Checklist

Version: 1.0
Status: ACTIVE

------------------------------------------------------------

MISSION

This checklist is mandatory before any generated code is accepted.

Never skip this review.

A file is NOT complete until every applicable item passes.

------------------------------------------------------------

LEVEL 1
PROJECT VALIDATION

✓ Uses current project architecture

✓ Compatible with existing project

✓ Preserves naming convention

✓ Preserves folder structure

✓ Preserves previous approved code

✓ Does not break existing workflow

✓ Compatible with future modules

------------------------------------------------------------

LEVEL 2
SCHEMA VALIDATION

database/schema.sql is the ONLY source of truth.

Verify:

✓ Table name

✓ Column names

✓ Column types

✓ Nullable

✓ Primary Keys

✓ Foreign Keys

✓ Unique Constraints

✓ Check Constraints

✓ Default Values

✓ Server Defaults

✓ Indexes

✓ Relationships

Nothing may differ from schema.sql.

------------------------------------------------------------

LEVEL 3
SQLALCHEMY VALIDATION

Verify:

✓ SQLAlchemy 2.x syntax

✓ DeclarativeBase

✓ Mapped[]

✓ mapped_column()

✓ relationship()

✓ ForeignKey()

✓ Index()

✓ server_default

✓ onupdate (only when required)

✓ No deprecated APIs

------------------------------------------------------------

LEVEL 4
PYTHON VALIDATION

Verify:

✓ Python 3.12+

✓ Type hints

✓ Clean imports

✓ No unused imports

✓ No duplicate imports

✓ No syntax errors

✓ No circular imports

✓ PEP8

------------------------------------------------------------

LEVEL 5
ARCHITECTURE VALIDATION

Verify:

✓ Repository Pattern

✓ Modular Design

✓ Schema First

✓ Database First

✓ No unnecessary abstraction

✓ No duplicated logic

✓ Scalable

------------------------------------------------------------

LEVEL 6
DOCUMENTATION

Verify:

✓ Class Docstrings

✓ Function Docstrings

✓ Relationship comments

✓ Clear naming

✓ Readable formatting

------------------------------------------------------------

LEVEL 7
CODE QUALITY

Verify:

✓ No placeholder code

✓ No TODO

✓ No fake implementation

✓ No commented dead code

✓ No debugging prints

✓ No magic numbers

✓ No unnecessary comments

------------------------------------------------------------

LEVEL 8
DATABASE SAFETY

Verify:

✓ FK correct

✓ Cascade correct

✓ Delete behavior correct

✓ Update behavior correct

✓ Timestamp handling correct

✓ No schema mismatch

------------------------------------------------------------

LEVEL 9
PROJECT MEMORY

Verify:

✓ Compatible with PROJECT_MEMORY.md

✓ Compatible with GEMINI.md

✓ Compatible with CURRENT_TASK.md

✓ Does not overwrite frozen code

✓ Extends project instead of rewriting it

------------------------------------------------------------

LEVEL 10
FINAL VALIDATION

Before approval confirm:

✓ Builds successfully

✓ Imports successfully

✓ No lint issues

✓ Ready for Git Commit

✓ Production Ready

------------------------------------------------------------

FAIL POLICY

If ANY item fails

STOP

Do NOT continue.

Fix only the failed section.

Never regenerate the whole file.

------------------------------------------------------------

PASS POLICY

If ALL checks pass

Status:

APPROVED

↓

Freeze File

↓

Git Commit

↓

Move to Next Task

------------------------------------------------------------

DEFINITION OF DONE

A file is DONE only when

✓ Schema Match

✓ Architecture Match

✓ SQLAlchemy Match

✓ Python Match

✓ Review Passed

✓ Ready for Production

Only then

ACCEPT

------------------------------------------------------------

END OF FILE