# Lab 11 — How Copilot Accesses Data — Graph, Permissions and the Oversharing Risk

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 03:** Data Governance, Copilot Data Access and Oversharing Control

## Objective

Trace how Copilot retrieves data through Microsoft Graph within user permissions, and demonstrate the oversharing risk on a real site.

## Context

This is the conceptual keystone of the whole course made concrete. Copilot never has its own god-mode access — it retrieves content through Microsoft Graph and the semantic index, strictly within what the signed-in user is already permitted to open. That sounds safe, and it is exactly why oversharing is dangerous: if a user can technically open a file because of a forgotten 'everyone' permission, Copilot will happily find and summarise it. In this lab you prove the mechanism, then manufacture and detect an oversharing case. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A demonstrated permission-trimming behaviour (a user only gets what they can access), plus an identified oversharing case on a SharePoint site and its remediation.

**Tools used:** Microsoft Graph, SharePoint permissions, sharing links, site access, semantic index (conceptual)

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Establish the principle in your Runbook in one line: Copilot answers only from content the signed-in user can already access, retrieved via Microsoft Graph and the semantic index — it is permission-trimmed.

   ```text
   Principle: Copilot = user's own access, retrieved through Graph. It never bypasses permissions.
   ```

2. Create the oversharing hazard deliberately, on a test site, so you can see and then fix it. On a test document library, add a 'People in your organisation' link or grant the 'Everyone except external users' claim.

   ```text
   Client Engagements (or a test site) -> a sensitive document -> Share -> 'People in <org>' link
   (or Site permissions -> add 'Everyone except external users' to a library)
   ```

3. Show the consequence with two accounts. As a pilot user who should NOT have business access, confirm you can nonetheless open the file because of the broad link — this is precisely what Copilot would surface.

4. Locate the broad grant. Use the site's permissions and the 'Manage access' pane on the file to see exactly who has access and via which link or group.

   ```text
   File -> Manage access -> Links / Direct access
   Site -> Settings -> Site permissions -> Advanced permissions settings
   ```

5. Remediate by least privilege. Remove the org-wide link (or the 'Everyone except external users' grant) and re-share to only the specific people who need it.

   ```text
   File -> Manage access -> remove the broad link/grant
   Re-share: 'Specific people' -> the intended users only
   ```

6. Re-test that the unauthorised user can no longer open the file, proving the remediation closed the path Copilot would have used.

7. Note the pre-Copilot rule in your Runbook: broad grants that were harmless when nobody searched become high-impact the instant Copilot is enabled, so oversharing must be closed BEFORE broad rollout.

   ```text
   Rule: close oversharing before enabling Copilot broadly; a 'harmless' org-wide link becomes a data-exposure the moment Copilot can find it.
   ```

8. Record the case in your Runbook: how you reproduced oversharing, how you detected it, and the least-privilege remediation you applied.

   ```text
   Log: Lab 11 — demonstrated Copilot's permission-trimmed access; reproduced and remediated an org-wide-link oversharing case on Client Engagements
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when you can show that a broad sharing link let an unintended user open a file, you removed the broad grant and re-shared to specific people, the unintended user is now denied, and your Runbook states why oversharing must be closed before Copilot rollout.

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

- **Previous:** [Lab 10 — Retention Policies and Data Lifecycle Management](../lab10-retention-policies-and-data-lifecycle-management/README.md)
- **Next:** [Lab 12 — DSPM for AI, Compliance Manager and Data Explorer](../lab12-dspm-for-ai-compliance-manager-and/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
