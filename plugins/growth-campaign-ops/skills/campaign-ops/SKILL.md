---
name: campaign-ops
description: Audit campaign tracking URLs, validate A/B experiment power, and assemble launch-ready marketing briefs.
---

# Growth & Marketing Campaign Operations

## When to Activate
- Auditing UTM-tagged campaign links, preparing launch briefs, reviewing funnel drop-offs, or sizing A/B experiments.

## Pre-Launch Checklist
1. **UTM Taxonomy Hygiene:**
   - Required parameters: `utm_source`, `utm_medium`, `utm_campaign` (optional: `utm_content`, `utm_term`).
   - Enforce lowercase snake_case or kebab-case, zero unencoded spaces, zero duplicate keys, and valid HTTPS destination URLs.
   - Standardize channels (`paid_social`, `paid_search`, `email`, `organic_social`, `partner`) so attribution never fractures.
2. **A/B Experiment Rigor:**
   - Compute required sample size per variant from baseline conversion rate, minimum detectable effect (MDE), `alpha = 0.05`, and `power = 0.80`.
   - Flag underpowered tests or peeking bias before launch.
3. **Funnel & Unit Economics:**
   - Report CAC, conversion rate per stage, ROAS, and payback period with explicit date ranges and attribution caveats.
