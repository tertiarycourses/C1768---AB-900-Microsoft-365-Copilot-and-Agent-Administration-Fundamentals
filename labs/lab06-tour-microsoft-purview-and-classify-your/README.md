# Lab 6 — Tour Microsoft Purview and Classify Your Data

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 02:** Microsoft Purview — Information Protection and Data Loss Prevention

## Objective

Navigate the Microsoft Purview solutions and use data classification to discover what sensitive data the tenant holds.

## Context

You cannot protect data you have not identified, so information protection starts with classification. In this lab you get oriented in the Microsoft Purview portal — the home of Information Protection, DLP, Insider Risk, Communication Compliance, Data Lifecycle Management and DSPM for AI — then use the built-in sensitive information types and trainable classifiers to see what confidential content already lives in your tenant. This inventory is the evidence base for the labels and DLP policies you build next. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

An orientation map of the Purview solutions, a run of Content Explorer showing classified content, and a shortlist of the sensitive information types that matter to your organisation.

**Tools used:** Microsoft Purview portal, data classification, sensitive information types, trainable classifiers, Content Explorer

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Open the Microsoft Purview portal and list the solutions available to you. Confirm you can see Information Protection, Data Loss Prevention, Data Lifecycle Management, Insider Risk Management, Communication Compliance and DSPM for AI (availability depends on your licensing).

   ```text
   Microsoft Purview portal: https://purview.microsoft.com
   -> Solutions (left navigation)
   ```

2. Turn on auditing if it is not already on, because most Purview solutions depend on it. Confirm the unified audit log is recording.

   ```text
   Microsoft Purview portal -> Audit -> confirm 'Auditing is on' (enable if prompted)
   ```

3. Explore the built-in sensitive information types (SITs) — the patterns Purview uses to recognise things like credit-card, NRIC/FIN and passport numbers. Find two or three relevant to your scenario.

   ```text
   Purview -> Information Protection -> Classifiers -> Sensitive info types
   Examples for the scenario: 'Credit Card Number', 'Singapore NRIC', financial account patterns
   ```

4. Look at trainable classifiers, which recognise categories of content by example rather than by pattern (contracts, financial statements, source code). Note which built-in classifiers you could use.

   ```text
   Purview -> Information Protection -> Classifiers -> Trainable classifiers
   ```

5. Run Content Explorer to see where classified content already sits across SharePoint, OneDrive and Exchange. Filter by a sensitive information type and open the list of matching locations.

   ```text
   Purview -> Information Protection -> Explorers -> Content explorer
   Filter by a sensitive info type -> review matching files and locations
   (Access requires the Content Explorer role groups.)
   ```

6. Draw up your organisation's shortlist of sensitive data. In your Runbook, list the three or four data types that most need protection and label enforcement in your tenant.

   ```text
   Sensitive data shortlist (scenario): client financial statements, engagement contracts, personal data (NRIC), pricing/rate cards
   ```

7. Confirm classification role access, since Content Explorer and the classifiers are gated by Purview role groups. Note who in the org would hold the Information Protection roles.

   ```text
   Purview -> Settings/Roles & scopes -> Role groups
   Relevant: Information Protection, Content Explorer Content Viewer / List Viewer
   ```

8. Record the classification baseline in your Runbook: which solutions you can access, that auditing is on, the SITs and classifiers you will rely on, and your sensitive-data shortlist.

   ```text
   Log: Lab 6 — Purview solutions mapped; auditing confirmed on; sensitive-data shortlist defined; Content Explorer reviewed
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when auditing is confirmed on, you have run Content Explorer against at least one sensitive information type and seen matching locations, and your Runbook lists the sensitive data types your labels and DLP will target.

## Troubleshooting

| Symptom | What to do |
|---|---|
| A setting or admin center a colleague can see is missing for me | This is almost always licensing. A feature only appears when the assigned license includes it — Entra ID P2, Defender, premium Purview and Copilot are separate entitlements. Check Billing -> Licenses and the user's assigned services. See Lab 2. |
| 'You don't have permission' or the blade is greyed out | Your account lacks the required admin role, or the role is eligible-not-active in PIM. Check your roles under Users -> (you) -> Roles, and activate the eligible role in PIM if needed. See Labs 1 and 5. |
| A Conditional Access policy locked out a user (or me) | Read the sign-in log Conditional Access tab to see which policy applied, and use the What If tool before enforcing. Always validate in report-only first, and keep a break-glass account excluded. See Lab 4. |
| A Purview solution says it is unavailable or unlicensed | Insider Risk, Communication Compliance, DSPM for AI and Data Lifecycle features require premium/E5 compliance licensing. Confirm the license, and confirm you are in the right Purview role group. See Labs 6 and 9. |
| A sensitivity label or DLP policy is not taking effect yet | Label and DLP policies can take time to publish and apply across workloads. Confirm the policy is enabled (not just saved), scoped to the right users/locations, and give it time to propagate. See Labs 7 and 8. |
| Content Explorer / Activity Explorer shows nothing | Auditing may be off, classification may not have run yet, or your role group lacks the Content Explorer viewer role. Confirm auditing is on and check Roles & scopes. See Lab 6. |
| A user can open a file they should not — Copilot would surface it | That is oversharing. Use Manage access on the file and the Data Access Governance reports to find the broad link or 'Everyone except external users' grant, remove it, and re-share to specific people. See Labs 11 and 13. |
| Copilot does not appear for a licensed user | Confirm the Microsoft 365 Copilot add-on is actually assigned (not just the base license), that the base license is supported, and allow time for provisioning. Check Users -> (user) -> Licenses and apps. See Lab 14. |
| Pay-as-you-go agent consumption is unbounded or unexpected | The billing policy scope is too wide or missing. Confirm the billing policy is linked to an Azure subscription and scoped to specific users/agents, not the whole tenant, and review consumption on a schedule. See Lab 15. |
| An agent answers from the wrong content or over-shares | Its knowledge source is too broad. Scope the agent to a specific site/library rather than all of SharePoint, tighten its instructions and refusal rule, and re-test in-scope and out-of-scope questions. See Lab 17. |
| An agent went live without review | Enable the agent approval process so agents are reviewed before reaching users, limit who may build agents, and put every agent on the monthly lifecycle review. See Labs 17 and 18. |

## Where This Goes Next

- **Previous:** [Lab 5 — Defender XDR, Secure Score, Audit Logs, PIM and App Registrations](../lab05-defender-xdr-secure-score-audit-logs/README.md)
- **Next:** [Lab 7 — Create and Publish Sensitivity Labels](../lab07-create-and-publish-sensitivity-labels/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
