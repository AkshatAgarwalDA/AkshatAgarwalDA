# AI-Assisted Investor Risk Profiler — Workflow Design Case Study

## Project overview

A MoneyCount-oriented workflow design for turning an investor questionnaire into a structured risk-profile report. The intended flow combines questionnaire responses, a transparent scoring framework and an LLM-generated plain-language summary.

**Status:** Workflow design / prototype specification. This repository does not claim that a production scoring engine or live client email automation has been deployed.

## Business problem

Financial-advisory teams need a consistent way to interpret investor questionnaire responses and communicate the resulting risk profile clearly. A useful report should explain the client's responses in accessible language while keeping the scoring rules explicit and reviewable.

## Workflow design

1. Capture client details and responses to a structured questionnaire.
2. Validate required fields and response completeness.
3. Apply a documented, deterministic scoring table.
4. Map the total score to an approved risk category.
5. Use an LLM to draft a concise 30–40-word explanation grounded only in the recorded responses.
6. Generate a branded HTML email report for review and delivery.
7. Retain an audit trail of the scoring version and assessment date.

## Five illustrative risk categories

- Conservative
- Moderately Conservative
- Moderate
- Moderately Aggressive
- Aggressive

The actual point allocation, maximum score, category thresholds and override rules must be formally approved and tested by the responsible financial-advisory/compliance owner before client use. An LLM must not invent or alter these rules.

## AI role and deterministic controls

The LLM's role is limited to summarising the client's answers in clear language. The numerical score and category should be calculated by deterministic, version-controlled logic—not generated freely by the LLM.

The summary should reference relevant factors such as investment horizon, income stability, loss tolerance and investment familiarity. It must not introduce facts absent from the questionnaire.

## Quality and safety checks

- Test edge cases and conflicting answers.
- Validate every score-to-category boundary.
- Compare repeated runs for summary consistency.
- Ensure the summary matches the stored answers.
- Keep the scoring rules versioned and auditable.
- Require authorised human review before relying on results for suitability or recommendations.
- Do not treat a questionnaire score as a substitute for a regulated suitability assessment.

## Suggested architecture

Questionnaire → response validation → deterministic scoring → category mapping → LLM summary → HTML report → authorised review and delivery.

## Tools and concepts

Claude / LLM prompting, structured questionnaire design, scoring logic, workflow automation, HTML email design, validation, auditability and responsible AI.

## Confidentiality

This public case study contains no client names, questionnaire submissions, financial account data, private links or internal MoneyCount source code.
