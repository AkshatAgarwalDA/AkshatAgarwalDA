# Claude-Assisted Asana Operations & Compliance Tracking

## Project overview

A workflow designed and operated at MoneyCount using Claude with connected Asana, Google Drive/Sheets and Gmail capabilities. It helps translate operational source information into structured Asana follow-ups, while preserving human review for ambiguous matches and exceptions.

This repository documents the workflow as a **sanitised portfolio case study**. It does not contain MoneyCount client records, PANs, folio numbers, internal spreadsheets, emails, credentials, or proprietary connector code.

## Business problem

Operational follow-ups can be spread across order reports, client-level Asana tasks and subtasks, spreadsheet status indicators, and compliance emails. Manually reconciling these sources is repetitive and creates a risk of missed or duplicated follow-ups.

## What the workflow does

### 1. Transaction/order query tracking

- Reviews the relevant order or transaction report and identifies client-level actions such as SIP stops, purchases, redemptions, switches and SIP-related follow-ups.
- Locates the corresponding parent task in Asana's Client Service project.
- Opens and checks relevant subtasks rather than relying only on a parent-task or client-name match.
- Reconciles available details such as client identity, PAN/client code where authorised, fund, folio, amount and transaction/order date.
- Identifies missing queries and potential mismatches for review.
- Creates query subtasks under the appropriate client task, using the agreed naming convention and including only the necessary operational details.
- Assigns the task to the designated owner, adds the relevant collaborators/followers and applies the requested due date.

### 2. Status validation and completion handling

- Checks the source sheet's status/colour indicators and validates the related Asana subtask before changing its status.
- Marks a query complete only when the source indicates that the transaction is reflected in the relevant investment system and the task details have been checked.
- Leaves rejected, unresolved, unmarked or otherwise ambiguous items open for follow-up.
- Adds an agreed audit comment when closing an eligible query.

### 3. Compliance email follow-ups

- Reviews authorised customer-care/compliance email information.
- Matches the email to the relevant client task using the available client identifier (for example, PAN where permitted).
- Creates a compliance follow-up with a clear title, concise action notes, owner, collaborators and due date.
- Highlights exceptions such as missing documents, KYC validation or bank-detail updates for human review.

## Workflow architecture

```mermaid
flowchart TD
    A[Order report / source sheet / compliance email] --> B[Claude reviews authorised source data]
    B --> C[Identify client and required action]
    C --> D[Find matching Asana parent task]
    D --> E[Inspect existing subtasks and compare details]
    E --> F{Reliable match?}
    F -- No --> G[Flag mismatch or request human review]
    F -- Yes --> H{Required follow-up already exists?}
    H -- Yes --> I[Validate details and current status]
    H -- No --> J[Create query subtask]
    J --> K[Set owner, collaborators, due date and notes]
    I --> L{Source confirms completion?}
    K --> L
    L -- Yes --> M[Add approved comment and mark complete]
    L -- No / unclear --> N[Leave open for follow-up]
    G --> O[Human review]
    N --> O
```

## Controls and safeguards

- **Source reconciliation:** Verify the actual subtask and its details; do not rely on a client-name-only match.
- **Duplicate prevention:** Inspect existing and older client tasks before creating a new query.
- **Exception handling:** Keep rejected, missing-colour, conflicting-date or otherwise unclear items open.
- **Least necessary data:** Use only information required to identify and action the follow-up.
- **Human oversight:** Escalate uncertain identity matches, conflicting source details and exceptions instead of guessing.
- **No invented completion:** Do not mark a task complete unless the source and task details support that action.
- **Confidentiality:** This public case study uses no real client information or internal company files.

## Tools and skills demonstrated

- Claude (LLM-assisted workflow orchestration and structured reasoning)
- Asana (parent tasks, subtasks, assignments, collaborators, due dates, comments and completion status)
- Google Sheets / Drive (source reports and status validation)
- Gmail (compliance follow-up source)
- Process mapping, data reconciliation, exception handling, task lifecycle management and operational controls

## My contribution

Designed and operated the Claude-assisted workflow: translated operational instructions into repeatable steps, validated client/task matches against source details, created and updated Asana follow-ups, and applied completion rules with exception handling and human review.

## Scope and transparency

This was an AI-assisted workflow using connected business applications, not a standalone software product or a custom Asana API application authored in this public repository. The actual workflow depends on authorised integrations and MoneyCount's internal operating procedures. No quantified time-saving or error-reduction claim is made because a measured baseline was not supplied.

## Portfolio note

All examples in this repository are illustrative. Names, identifiers, amounts and records are synthetic. Do not use this documentation as financial, investment, legal or compliance advice.
