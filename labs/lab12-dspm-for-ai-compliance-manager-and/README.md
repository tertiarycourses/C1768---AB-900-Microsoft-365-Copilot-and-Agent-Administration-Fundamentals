# Lab 12 — DSPM for AI, Compliance Manager and Data Explorer

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 03:** Data Governance, Copilot Data Access and Oversharing Control

## Objective

Use DSPM for AI to discover AI-related data risk, read Compliance Manager for improvement actions, and use the Explorers as your governance evidence base.

## Context

With permissions understood, you now turn on the tooling that watches AI-specific data risk and measures your overall posture. Data Security Posture Management for AI discovers where AI (including Copilot) is touching sensitive data and flags risky prompts and exposure. Compliance Manager scores your compliance and hands you prioritised improvement actions. Content Explorer and Activity Explorer are your evidence base — where classified content is, and what is happening to it. Together they tell you whether the tenant is genuinely Copilot-ready. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A DSPM for AI review with at least one recommendation noted, a Compliance Manager improvement action identified, and an Activity Explorer review of label activity.

**Tools used:** Microsoft Purview DSPM for AI, Compliance Manager, Content Explorer, Activity Explorer

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Open DSPM for AI and run the initial discovery. Review the recommendations it surfaces about AI data risk and Copilot readiness.

   ```text
   Purview -> DSPM for AI (Data Security Posture Management for AI)
   -> Overview / Recommendations -> review and enable recommended policies
   ```

2. Turn on a DSPM for AI recommended policy — for example detecting sensitive info in AI prompts and responses, or a one-click policy set for securing Copilot.

   ```text
   DSPM for AI -> Recommendations -> (e.g.) 'Detect risky interactions in AI apps' / 'Protect sensitive data referenced in Copilot' -> enable
   ```

3. Review AI activity reports to see how DSPM for AI reports prompts and responses interacting with sensitive data across Copilot and other AI apps.

   ```text
   DSPM for AI -> Reports / Activity explorer -> filter to AI activity
   ```

4. Open Compliance Manager and read your compliance score and the assessment it maps to. Note that the score is driven by concrete improvement actions.

   ```text
   Purview -> Compliance Manager -> Overview (compliance score)
   ```

5. Pick one improvement action, read what it requires, and note its point value and status. Link it back to something you already did (e.g. MFA, DLP) or plan to do.

   ```text
   Compliance Manager -> Improvement actions -> (select one) -> read implementation and testing guidance
   ```

6. Use Activity Explorer to see what is happening to labelled content — label applied, changed, downgraded, or a DLP rule matched. This is your ongoing evidence of governance in action.

   ```text
   Purview -> Information Protection -> Explorers -> Activity explorer
   Filter: activity type = 'Label applied' / 'Label changed' / 'DLP rule matched'
   ```

7. Confirm Content Explorer still reflects your labelling from Lab 7, closing the loop between classify, label and monitor.

   ```text
   Purview -> Information Protection -> Explorers -> Content explorer -> filter by sensitivity label
   ```

8. Record the posture in your Runbook: the DSPM for AI recommendation you enabled, your Compliance Manager score and the action you chose, and that Activity Explorer confirms labelling is happening.

   ```text
   Log: Lab 12 — DSPM for AI discovery run + 1 policy enabled; Compliance Manager score noted + 1 improvement action; Activity Explorer confirms label activity
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when DSPM for AI has run its discovery and you have enabled at least one of its recommendations, you have identified a specific Compliance Manager improvement action with its point value, and Activity Explorer shows real label activity in your tenant.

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

- **Previous:** [Lab 11 — How Copilot Accesses Data — Graph, Permissions and the Oversharing Risk](../lab11-how-copilot-accesses-data-graph-permissions/README.md)
- **Next:** [Lab 13 — eDiscovery, SharePoint Advanced Management and Data Access Governance](../lab13-ediscovery-sharepoint-advanced-management-and-data/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
