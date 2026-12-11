# Claude-Assisted Goal-Based SIP Step-Up Calculator

## Project overview

A goal-based SIP planning calculator developed with Claude-assisted workflow design for MoneyCount. The tool helps translate a client's financial goal into a structured investment-planning illustration, including SIP step-ups, inflation assumptions, existing lump-sum investments and projected shortfalls.

This portfolio case study describes the workflow and calculation requirements. It does not publish MoneyCount's private implementation, client data, internal templates or proprietary code.

## Business problem

Clients often need to understand whether their current SIP contribution is aligned with a future financial goal. A useful planning illustration should account for the goal amount, time horizon, expected inflation, periodic contribution increases and any existing lump-sum investment, then explain a potential shortfall in a client-friendly report.

## Core workflow and features

- **Goal-based planning:** Capture the client's goal, target amount and investment horizon.
- **SIP step-up:** Model a percentage-based annual SIP increase in the current workflow.
- **Lump-sum consideration:** Include an existing lump-sum investment where applicable.
- **Inflation adjustment:** Estimate the future cost of a goal using the selected inflation assumption.
- **Shortfall analysis:** Compare the projected investment value with the inflation-adjusted goal and highlight any gap.
- **Return assumption control:** Apply the stated maximum expected-return assumption of 13% in line with the internal planning constraint described for this workflow; this is an illustration assumption, not a guaranteed or recommended return.
- **Client-ready output:** Generate a branded report with client- and goal-specific headings, clear figures and a visual allocation/projection chart.

## Calculation logic — conceptual

1. Capture goal amount, years remaining, SIP amount, annual step-up rate, assumed annual return, inflation assumption and optional lump sum.
2. Estimate the future goal cost after inflation.
3. Project SIP contributions with the selected annual step-up and assumed return.
4. Project the optional lump sum separately using the same stated return assumption where applicable.
5. Combine projected values and compare them with the inflation-adjusted goal.
6. Calculate and display the surplus or shortfall.
7. Present assumptions and results clearly in the client report.

All formulas, compounding conventions, contribution timing and rounding should be validated against the actual calculator before being used for financial decisions. This README is a high-level description, not an executable calculation specification.

## Current and planned scope

- **Current workflow described:** Percentage-based annual SIP step-up, goal inflation, lump-sum input, projected value and shortfall illustration, branded client report.
- **Planned enhancement:** Fixed-rupee annual SIP step-up option alongside the percentage-based step-up.

The fixed-rupee step-up is identified as a future enhancement, not represented as an already released feature.

## Role of Claude

Claude was used to assist with workflow design, calculation requirements, report structure and presentation. Numerical outputs should be produced by explicit calculation logic and checked; an LLM should not invent assumptions or independently determine investment suitability.

## Tools and concepts

Claude, prompt engineering, financial modelling, SIP projections, compound-growth calculations, inflation adjustment, goal planning, scenario analysis, data visualisation and client-report automation.

## Controls and limitations

- Clearly disclose the assumed return, inflation rate, time horizon and step-up method.
- Do not describe projected returns as guaranteed.
- Validate calculations with independent test cases before client use.
- Distinguish nominal projected value from inflation-adjusted goal value.
- Treat the result as an educational planning illustration, not a personalised investment recommendation.
- Use only authorised client information and remove personal/financial identifiers from public examples.

## Confidentiality

This public case study contains no client names, account details, internal MoneyCount files, private links or proprietary source code. Any screenshots or sample reports added later must be anonymised and approved for public sharing.
