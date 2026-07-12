# DATABASE.md

# Social Media Scheduler

## Database Architecture & Engineering Guide

Version: 1.0

Owner: Suraj

Database Engine:
SQLite (Development)
PostgreSQL (Production)

ORM:
SQLAlchemy 2.x

Status:
Production Architecture

---

# PURPOSE

This document is the single source of truth for the database layer.

Every developer and every AI agent MUST read this file before:

• Creating models
• Editing models
• Writing queries
• Creating migrations
• Writing tests
• Building APIs

Never modify the database without updating this document.

---

# DATABASE GOALS

The database must be

✔ Stable

✔ Fast

✔ Scalable

✔ AI Friendly

✔ Migration Safe

✔ Production Ready

✔ Fully Relational

✔ Easy to Maintain

---

# DATABASE LAYERS

Research Layer

↓

Filtering Layer

↓

Content Layer

↓

Publishing Layer

↓

Analytics Layer

↓

Learning Layer

---

# COMPLETE DATA FLOW

News Sources

↓

News Stories

↓

Duplicate Detection

↓

Research Logs

↓

AI Content Generation

↓

Publish Queue

↓

Publishing

↓

Analytics

↓

Learning Archive

↓

Future AI Improvements

No step should bypass this pipeline.

---

# TABLES

## 1 NewsSource

Purpose

Stores trusted news publishers.

Examples

OpenAI

Google AI

Anthropic

Meta AI

Microsoft

Fields

id

source_name

source_url

source_type

category

language

country

reliability_score

is_active

created_at

updated_at

Relationships

One Source

↓

Many News Stories

---

## 2 NewsStory

Purpose

Stores approved news.

Contains

Title

Summary

Original URL

Category

Author

Language

AI Score

Confidence

Status

Article Hash

Relationships

NewsSource

↓

NewsStory

↓

ContentPost

↓

LearningArchive

---

## 3 ArticleHash

Purpose

Prevent duplicate processing.

Rules

One hash

=

One article

Never process same hash twice.

---

## 4 ResearchLog

Purpose

Track every research execution.

Stores

Execution Time

Status

Errors

Approved Articles

Rejected Articles

Duplicate Articles

---

## 5 ContentPost

Purpose

Stores AI generated content.

Platforms

Instagram

Facebook

X

LinkedIn

Contains

Caption

CTA

Hashtags

Image Prompt

Review Status

Version

---

## 6 PublishQueue

Purpose

Stores scheduled posts.

Queue States

Queued

Processing

Published

Failed

Cancelled

Retry

---

## 7 PublishedPost

Purpose

Stores successful posts.

Contains

Platform ID

Published URL

Publish Time

Response JSON

---

## 8 Analytics

Purpose

Collect platform metrics.

Stores

Reach

Likes

Shares

Comments

Clicks

Saves

Engagement Rate

Collected Time

---

## 9 LearningArchive

Purpose

AI learning database.

Stores

Feedback

Optimization Score

Recommendations

Historical Learning

Future Improvements

---

# RELATIONSHIPS

NewsSource

1

↓

Many

NewsStory

NewsStory

1

↓

Many

ContentPost

ContentPost

1

↓

Many

PublishQueue

PublishQueue

1

↓

1

PublishedPost

PublishedPost

1

↓

1

Analytics

NewsStory

↓

LearningArchive

ContentPost

↓

LearningArchive

PublishedPost

↓

LearningArchive

---

# INDEX STRATEGY

Every searchable column must have an index.

Examples

source_id

status

platform

article_hash

published_at

scheduled_time

learning_type

Never create unnecessary indexes.

---

# FOREIGN KEY RULES

Every relationship must define

ON UPDATE

ON DELETE

Cascade behavior

Never leave relationships undefined.

---

# DATA INTEGRITY

Unique

Original URL

Article Hash

Source Name

Source URL

Not Null

Primary Keys

Foreign Keys

Titles

Captions

Platform

Queue Time

---

# AI RULES

Before inserting data

Validate

↓

Check Duplicate

↓

Check Foreign Keys

↓

Insert

↓

Commit

↓

Log

↓

Return

Never skip validation.

---

# PERFORMANCE RULES

Avoid N+1 Queries

Use ORM Relationships

Index Search Columns

Batch Inserts

Reuse Sessions

Lazy Load when possible

Never load unnecessary data.

---

# SECURITY RULES

Never store

Passwords

Tokens

Secrets

Private Keys

Sensitive credentials belong only in .env

---

# MIGRATION RULES

Every schema change requires

Model Update

Migration

Tests

Documentation Update

Git Commit

No manual database edits.

---

# TESTING REQUIREMENTS

Every table must have

Creation Test

Relationship Test

Constraint Test

CRUD Test

Cascade Test

Duplicate Test

Performance Test

---

# FUTURE TABLES

Notification

User

Audit Log

Media Assets

Publishing History

API Keys

Webhook Events

AI Memory

These tables should not be created until required.

---

# DATABASE QUALITY CHECKLIST

Before every commit verify

✓ Models compile

✓ Relationships work

✓ Foreign Keys valid

✓ Constraints valid

✓ Tests pass

✓ Documentation updated

✓ No duplicate tables

✓ No orphan records

✓ Migration safe

---

# DEFINITION OF DONE

Database work is complete only if

✓ Models Updated

✓ Relationships Verified

✓ Tests Passed

✓ Documentation Updated

✓ AI Review Passed

✓ Git Ready

Otherwise

The database is NOT production ready.

---

END OF DATABASE.md