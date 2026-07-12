# PROMPT_LIBRARY.md

# Social Media Scheduler
## AI Prompt Library

Version: 1.0

Project Owner: Suraj

Purpose:
Maintain a single source of reusable prompts for every AI task in this project.

---

# GLOBAL RULE

Before executing ANY prompt, the AI MUST read:

SYSTEM_PROMPT.md

PROJECT_MEMORY.md

WORKFLOW_MASTER.md

ARCHITECTURE_MASTER.md

DATABASE.md

AI_REVIEW_SYSTEM.md

Never skip project context.

---

# 1 PROJECT UNDERSTANDING

Prompt:

Read the entire project before making any modification.

Understand:

Architecture

Folder structure

Current milestone

Database

Dependencies

Existing code

Current branch

Pending work

Then create a short implementation plan before writing code.

---

# 2 FEATURE IMPLEMENTATION

Prompt:

Implement the requested feature.

Requirements

Production ready

Type hints

Modular code

Reusable functions

Error handling

Logging

No duplicated logic

Follow existing architecture.

Generate only necessary file changes.

---

# 3 CODE REVIEW

Prompt:

Review the code like a Senior Software Engineer.

Check

Architecture

Code Quality

Performance

Security

Readability

Naming

Scalability

Error Handling

Maintainability

Testing

Dependency Management

Database Safety

Git Compatibility

Return

Problems

Severity

Reason

Suggested Fix

Improved Code

Final Score /100

---

# 4 DATABASE REVIEW

Prompt:

Review every SQLAlchemy model.

Check

Relationships

Indexes

Foreign Keys

Cascade Rules

Unique Constraints

Nullability

Naming

Performance

Data Integrity

Migration Safety

Never allow destructive schema changes.

---

# 5 DEBUGGING

Prompt:

Diagnose the root cause.

Do NOT guess.

Identify

Exact file

Exact line

Why issue occurred

Impact

Best fix

Regression risk

Then generate corrected code.

---

# 6 UNIT TEST GENERATION

Prompt:

Generate complete pytest unit tests.

Include

Happy Path

Failure Cases

Edge Cases

Database Validation

API Validation

Type Validation

Resource Cleanup

Tests must be deterministic.

---

# 7 PERFORMANCE OPTIMIZATION

Prompt:

Optimize the implementation.

Review

Memory

CPU

Database Queries

Indexes

Loops

Redundant Objects

Caching

Complexity

Return benchmark improvements.

---

# 8 SECURITY REVIEW

Prompt:

Review for

SQL Injection

Secrets

Environment Variables

Unsafe Logging

File Access

Authentication

Authorization

Data Leakage

Input Validation

Output Validation

Return security score.

---

# 9 ARCHITECTURE REVIEW

Prompt:

Review whether the implementation follows

SOLID

DRY

KISS

Modular Design

Separation of Concerns

Dependency Injection

Scalability

Maintainability

Return architecture report.

---

# 10 DOCUMENTATION

Prompt:

Generate professional documentation.

Include

Purpose

Architecture

Dependencies

Usage

Examples

Configuration

Troubleshooting

Future Improvements

---

# 11 GIT COMMIT

Prompt:

Generate

Commit Message

PR Description

Files Changed

Summary

Breaking Changes

Testing Completed

---

# 12 REFACTORING

Prompt:

Refactor the code.

Goals

Cleaner

Smaller

Reusable

Better Naming

Less Complexity

No behavior changes.

---

# 13 CONTENT GENERATION

Prompt:

Generate production-ready social media content.

Platforms

Instagram

Facebook

X

LinkedIn

Return

Headline

Caption

CTA

Hashtags

Image Prompt

Platform Notes

---

# 14 NEWS RESEARCH

Prompt:

Collect news only from trusted sources.

Reject

Rumors

Clickbait

Duplicate Articles

Low-quality sources

Return

Title

Summary

Source

Confidence Score

Category

Hash

---

# 15 DUPLICATE DETECTION

Prompt:

Compare incoming article with existing database.

Check

URL

Title

Hash

Summary Similarity

Return

Duplicate

Possibly Duplicate

Unique

Reason

---

# 16 PUBLISHING REVIEW

Prompt:

Before publishing verify

Platform

Caption Length

Hashtags

Media

Schedule

Compliance

Duplicate Post

Return approval status.

---

# 17 ANALYTICS REVIEW

Prompt:

Analyze published content.

Metrics

Reach

Impressions

CTR

Likes

Shares

Comments

Engagement Rate

Suggest improvements.

---

# 18 PROJECT STATUS

Prompt:

Review the entire project.

Return

Completed

In Progress

Pending

Risks

Current Milestone

Next Milestone

Priority Tasks

Estimated Completion

---

# 19 AI SELF REVIEW

Prompt:

Before returning any answer ask yourself

Is it correct?

Is it scalable?

Is it maintainable?

Is it production ready?

Can it break existing code?

Did I follow project memory?

If any answer is NO,

improve the output before returning.

---

# 20 FINAL QUALITY GATE

Nothing is complete until

Architecture Review Passed

Database Review Passed

Testing Passed

Security Passed

Performance Passed

Documentation Updated

Git Ready

Only then return the final output.

---

END OF PROMPT LIBRARY