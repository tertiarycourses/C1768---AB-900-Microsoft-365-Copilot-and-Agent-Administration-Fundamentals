# Lab 16 — Copilot Analytics, Adoption and Prompt Management

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 04:** Microsoft 365 Copilot and Agent Administration

## Objective

Measure Copilot usage and adoption, and manage the prompt library that keeps usage effective and on-pattern.

## Context

A rollout you cannot measure is a rollout you cannot defend, so this lab is about visibility and enablement. You open Copilot Analytics and the adoption dashboards to see who is using Copilot, how often and where value is landing, and you learn to read the signals that tell you a ring is ready to expand. Then you manage prompts — saving, sharing, scheduling and deleting them — because a curated prompt library is the fastest way to lift adoption and keep people using Copilot well. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A read of the Copilot adoption dashboard with the key metrics noted, and a managed prompt library (a shared prompt created, and the save/share/schedule/delete controls understood).

**Tools used:** Copilot Analytics, Viva Insights adoption dashboard, Microsoft 365 admin center usage reports, prompt gallery and management

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Open the Copilot usage and adoption reporting in the admin center and note the headline metrics: enabled users, active users and usage by app.

   ```text
   Microsoft 365 admin center -> Reports -> Usage -> Microsoft 365 Copilot
   (also Copilot -> Overview for adoption at a glance)
   ```

2. Open the richer Copilot Analytics / Viva adoption dashboard if available, and identify the metrics that indicate real adoption versus mere licence assignment.

   ```text
   Copilot Analytics (Viva Insights) -> adoption dashboard
   Read: active users trend, actions taken, per-app usage, retention
   ```

3. Define your ring-expansion signal from these metrics, and record it, so expansion is data-driven not calendar-driven.

   ```text
   Expansion signal: e.g. >=70% of Ring 0 active weekly for 3 weeks AND zero unresolved DLP incidents -> expand to Ring 1.
   ```

4. Turn to prompts. Open the prompt gallery and review how prompts are provided and discovered by users.

   ```text
   Microsoft 365 Copilot -> prompt gallery (in Copilot Chat / admin-curated prompts)
   ```

5. Create and share a prompt for the pilot. Save a useful, scenario-relevant prompt and share it so pilot users can find and reuse it.

   ```text
   Copilot Chat -> a good prompt -> Save
   Share the saved prompt with Copilot Pilot (or submit for the admin-curated gallery)
   Example: 'Summarise this client engagement letter and list the deliverables and deadlines.'
   ```

6. Practise the full prompt lifecycle: save, share, schedule (where supported) and delete, so you can curate the library over time.

   ```text
   Prompt controls: Save -> Share -> Schedule (if available) -> Delete
   Remove low-quality or outdated prompts so the library stays trustworthy.
   ```

7. Tie adoption to governance in one line: rising adoption must be watched alongside DLP and oversharing signals, not celebrated on its own.

   ```text
   Note: review adoption together with DLP alerts and Data Access Governance each cycle.
   ```

8. Record the adoption and prompt approach in your Runbook: the metrics you track, your expansion signal, and the curated prompt(s) you shared.

   ```text
   Log: Lab 16 — Copilot adoption metrics tracked; data-driven ring-expansion signal defined; curated prompt created and shared to Copilot Pilot
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when you can read the Copilot adoption metrics for your tenant and state a data-driven signal for expanding the rollout, and you have created and shared at least one curated prompt and can describe the save/share/schedule/delete lifecycle.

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

- **Previous:** [Lab 15 — Configure Copilot Features and Manage Billing Policies](../lab15-configure-copilot-features-and-manage-billing/README.md)
- **Next:** [Lab 17 — Create an Agent, Configure Access and Run It Through Approval](../lab17-create-an-agent-configure-access-and/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
