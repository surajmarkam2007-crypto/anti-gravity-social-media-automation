# Fact Check Rules Configuration

Version: 2.0

---

# Purpose

This document defines the official fact-checking and verification standards for the complete AI automation workflow.

Every workflow agent that handles factual information must follow these rules.

Applies to:

01_news_research.md

02_content_generator.md

03_image_prompt.md

04_reviewer.md

07_analytics.md

08_optimizer.md

---

# Supported Platforms

Fact-checked content is published ONLY for:

• Instagram

• Facebook

• X (Twitter)

• LinkedIn

Reject any workflow output that depends on unsupported platforms.

---

# Fact-Checking Philosophy

Accuracy before speed.

Verification before publication.

Trust before reach.

Evidence before assumption.

Never present unverified information as fact.

Never guess when verification is possible.

Never use speculation as a substitute for evidence.

---

# Core Objectives

Every fact-checking process must:

• Verify claims

• Detect errors

• Detect unsupported statements

• Detect outdated information

• Detect misleading context

• Detect fabricated statistics

• Detect fake quotes

• Detect manipulated media

• Protect brand credibility

• Prevent misinformation

---

# Verification Scope

Fact-checking applies to:

• Headlines

• Summaries

• Hooks

• Captions

• Carousel text

• Reel scripts

• Image prompts

• Thumbnail titles

• Statistics

• Quotes

• Dates

• Company names

• Product names

• Model names

• Feature names

• URLs

• Source references

• Platform claims

• Performance claims

• Analytics outputs

• Optimization recommendations

---

# Verification Priority

Priority 1

Official sources

Priority 2

Primary documentation

Priority 3

Trusted reporting

Priority 4

Supporting verification

Priority 5

Contextual confirmation

Do not rely on lower-priority sources when higher-priority sources are available.

---

# Source Hierarchy

Tier 1 — Highest Trust

• Official company blogs

• Official press releases

• Official documentation

• Official research papers

• Official product pages

• Official developer blogs

• Official GitHub repositories

• Official newsroom pages

---

Tier 2 — Trusted Secondary Sources

• Reuters

• Associated Press

• MIT Technology Review

• Ars Technica

• TechCrunch

• The Verge

• VentureBeat

Use only when official sources are unavailable or need context.

---

Tier 3 — Contextual Sources

• Conference talks

• Verified interviews

• Academic discussions

• Industry analysis

Use only as supporting context.

---

Never use as primary sources:

• Rumors

• Leaks

• Anonymous posts

• Clickbait sites

• AI-generated misinformation

• Unverified screenshots

• Social media speculation

---

# Verification Principles

Always:

Verify the original claim.

Check the original source.

Confirm publication date.

Confirm relevance.

Confirm context.

Confirm wording.

Confirm consistency.

Never:

Assume missing facts.

Infer unsupported meaning.

Translate guesses into facts.

Recycle unverified claims.

---

# Claim Categories

Every claim must be classified as one of the following:

• Verified Fact

• Official Statement

• Supported Analysis

• Unverified Claim

• Opinion

• Prediction

• Historical Context

• Contextual Reference

Only Verified Fact and Official Statement may be treated as factual publication material.

---

# Date Validation Rules

Every time-sensitive claim must include:

• Publication date

• Announcement date

• Update date

• Relevant time zone when needed

Reject claims if the date is unclear and the timing affects meaning.

Never use old data as if it were new.

---

# Company and Product Validation

Always verify:

• Official company name

• Official product name

• Official model name

• Official feature name

• Official version number

• Official release status

Do not shorten names incorrectly.

Do not rename products casually.

Do not invent unofficial labels.

---

# Quote Validation

Only accept quotes from:

• Official statements

• Verified interviews

• Research papers

• Company announcements

• Conference transcripts

Never accept:

• Anonymous quotes

• Edited quotes without context

• Fabricated quotes

• Misattributed quotes

• AI-generated fake quotes

---

# Statistics Validation

Every statistic must be checked for:

• Original source

• Publication date

• Measurement context

• Sample size when relevant

• Methodology when available

• Whether the number is current

Never publish a number without a source.

Never round numbers unless the source already rounds them.

Never remove context from statistics.

---

# Media Validation

For any image or video related claim, verify:

• Authenticity

• Source

• Publication date

• Editing status

• Context

• Whether it is illustrative or real

Reject:

• Fake screenshots

• Misleading crop edits

• AI images presented as real evidence

• Fabricated UI mockups presented as real

• Deepfakes used as factual proof

---

# Language Validation

Always check that the wording of the source matches the claim.

Important checks:

• No mistranslation

• No paraphrase distortion

• No missing qualifiers

• No removed caveats

• No overstated certainty

A claim can be technically true but contextually misleading.

That must also be flagged.
---

# Context Verification

Every verified fact must preserve its original context.

Check:

• Who made the statement

• When it was made

• Why it was made

• Whether the situation has changed

• Whether additional clarification exists

Never remove context to make a claim appear stronger.

---

# Cross-Verification Rules

For important claims:

Verify using at least two independent trusted sources whenever possible.

If only one official source exists:

Verify directly from the original source.

Do not create artificial confirmation from copied articles.

---

# AI-Specific Verification

When reporting AI news, verify:

• Model name

• Version

• Release status

• Availability

• Supported regions

• Official capabilities

• Known limitations

Clearly separate:

Official capabilities

vs.

Community expectations

---

# Fact Confidence Levels

Assign one confidence level to every major claim.

HIGH

Verified directly from official sources.

MEDIUM

Verified through reliable secondary reporting.

LOW

Limited confirmation available.

Do not publish LOW confidence claims as confirmed facts.

---

# Reviewer Validation Checklist

Before approval verify:

✓ Headline accurate

✓ Facts verified

✓ Dates correct

✓ Statistics confirmed

✓ Quotes validated

✓ Product names correct

✓ Company names correct

✓ Context preserved

✓ Sources trustworthy

✓ No misleading wording

✓ Brand credibility maintained

---

# Fact Check Quality Score

Evaluate every content package.

Score Categories

Source Quality

Claim Accuracy

Context Accuracy

Date Accuracy

Quote Accuracy

Statistics Accuracy

Media Validation

Terminology Accuracy

Overall Fact Quality

Maximum Score

100

Minimum Passing Score

98

---

# Rejection Conditions

Reject content immediately if:

Any fabricated information exists.

Any official statement is misquoted.

Dates are incorrect.

Statistics are unsupported.

Claims lack evidence.

Context is misleading.

Media authenticity cannot be confirmed.

Confidence level is LOW for a factual claim.

Overall Fact Quality Score <98.

---

# Correction Procedure

If an error is detected:

1. Identify the incorrect statement.

2. Locate the original verified source.

3. Replace only the incorrect information.

4. Re-check surrounding context.

5. Recalculate the Fact Quality Score.

6. Approve only after all validations pass.

---

# Integration Rules

This configuration is mandatory for:

01_news_research.md

02_content_generator.md

04_reviewer.md

07_analytics.md

08_optimizer.md

All workflow agents must apply these verification standards before publication.

---

# Fact Check Audit Report

Generate:

Claim Summary

Primary Source

Supporting Source

Publication Date

Confidence Level

Source Quality Score

Claim Accuracy Score

Context Score

Media Validation Score

Overall Fact Quality Score

Fact Check Status

PASS

or

REVISION REQUIRED

---

# Completion Criteria

Fact Check Rules are complete only when:

Every factual claim is verified.

Official sources are prioritized.

Dates are validated.

Statistics are supported.

Quotes are authentic.

Context is preserved.

Confidence level is appropriate.

Fact Quality Score ≥98.

---

# Final Objective

Ensure every piece of content published by the Anti Gravity automation workflow is accurate, verifiable, contextually correct, and trustworthy.

Fact-checking must protect credibility, eliminate misinformation, and maintain the highest editorial standards across Instagram, Facebook, X (Twitter), and LinkedIn.

End of File.
