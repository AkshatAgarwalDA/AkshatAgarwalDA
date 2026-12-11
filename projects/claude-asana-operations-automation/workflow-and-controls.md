# Workflow detail: validation, task creation and controls

## A. Source-to-task reconciliation

1. Identify the relevant source report or authorised email.
2. Extract the client identifier and action details.
3. Search the appropriate Asana project for the client parent task.
4. Open the relevant subtasks and compare the available attributes:
   - Client name and authorised client identifier
   - Transaction/action type
   - Fund or product
   - Folio or account reference, where relevant
   - Amount
   - Order/transaction date
5. Check whether the follow-up already exists, including older or duplicate client tasks.
6. Create a new subtask only when the action is not already appropriately tracked.

## B. Task creation fields

| Field | Handling |
|---|---|
| Parent task | Correct client task in the designated service project |
| Subtask title | Action type and date in the approved naming convention |
| Description/notes | Only necessary fund/product, folio and amount details |
| Assignee | Designated operational owner |
| Collaborators | Approved reviewers/followers |
| Due date | Date instructed by the process owner |
| Comment | Approved operational status note, where applicable |

## C. Status decision rules

| Source / validation result | Task handling |
|---|---|
| Source explicitly confirms reflected/completed and subtask details match | Add the approved comment and mark complete |
| Transaction rejected | Leave open and record/retain the rejection context |
| Source status is blank, missing or ambiguous | Leave open for review |
| Client, fund, folio, amount or date does not reconcile | Do not complete; escalate for human review |
| Existing duplicate or older task found | Review before creating another task |

## D. Compliance email follow-up

1. Review the authorised compliance/customer-care email.
2. Identify the client using the approved identifier.
3. Find the matching client task in Asana.
4. Confirm the email's action points and current status.
5. Create a compliance follow-up with a concise title and action notes.
6. Assign the designated owner, add approved collaborators and set the instructed due date.
7. Flag missing or conflicting information for review.

## E. Example using synthetic data

A fictional client has an action to stop a recurring investment. The source sheet indicates the transaction has been reflected. The workflow locates the client's parent task, checks that the corresponding subtask has the same action and date, adds the approved status comment and marks only that subtask complete.

If the source instead shows a rejection, the task remains open. If the amount or date differs, the workflow flags the discrepancy rather than treating it as a match.

## F. Operating principles

- Match on multiple relevant fields, not name alone.
- Verify the subtask, not just the parent task.
- Prevent duplicate task creation.
- Preserve source evidence and avoid unsupported status changes.
- Keep ambiguous items open.
- Protect all personal and financial information.
