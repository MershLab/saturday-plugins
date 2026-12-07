---
name: healthcare-rcm
description: Scrub healthcare claims for missing identifiers, coding mismatches, and payer denial root causes with strict PHI hygiene.
---

# Healthcare Revenue Cycle (RCM) Auditing

## When to Activate
- Scrubbing medical claims (EDI 837 / CMS-1500 / UB-04 / CSV claim batches) prior to submission.
- Triaging remittance advices (EDI 835) and CARC/RARC denial codes for rework or appeals.

## PHI Hygiene (Mandatory)
- Keep all patient data strictly inside the local workspace; never echo full SSNs, DOBs, or unnecessary PHI into logs or external commands. Use masked claim IDs in summaries.

## Pre-Submission Scrubbing Rules
1. **Provider & Payer IDs:** validate 10-digit NPI (Luhn check digit with prefix `80840`), valid taxonomy code, and payer ID.
2. **Dates & Timely Filing:** confirm `service_date <= submission_date`, valid admission/discharge ordering, and flag claims approaching payer timely-filing windows.
3. **Coding & Modifiers:** check ICD-10-CM syntax (`^[A-TV-Z][0-9][0-9AB](\.[0-9A-TV-Z]{1,4})?$`), 5-character CPT/HCPCS codes, valid diagnosis pointers (`1`–`4`), and required modifiers (`25`, `59`, `LT`/`RT`, `95` telehealth).
4. **Financial balance:** verify sum of service-line charges equals total claim charge to the cent (`Decimal`).

## Denial Triage Buckets
Group CARC/RARC codes into: **Eligibility/Coverage** (`CO-27`, `CO-29`), **Coding/Bundling** (`CO-4`, `CO-97`, `CO-11`), **Prior Auth / Medical Necessity** (`CO-197`, `CO-50`), and **Duplicate / Coordination of Benefits** (`CO-18`, `CO-22`), with concrete appeal checklists for each.
