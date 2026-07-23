# Lab 14 — Copilot vs Agents, Licensing Models and Assigning Licenses

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 04:** Microsoft 365 Copilot and Agent Administration

## Objective

Distinguish built-in Copilot from agents, compare the licensing models, and assign Copilot licenses to your pilot group.

## Context

Now that the tenant is safe, you decide how Copilot is paid for and who gets it. First you pin down the difference between built-in Copilot — the assistant across the Microsoft 365 apps — and agents, the scoped assistants you build for specific tasks. Then you compare the two commercial models: a per-user monthly Copilot licence versus pay-as-you-go metered consumption for agents. Finally you assign Copilot licences to your pilot group, reusing the group-based licensing you set up in Lab 2. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A documented Copilot-vs-agents and monthly-vs-PAYG decision, and Microsoft 365 Copilot licences assigned to the pilot group (or the assignment walked through where licences are unavailable).

**Tools used:** Microsoft 365 admin center (Copilot, Billing, Licenses), group-based licensing, Copilot licensing models

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Write the Copilot-vs-agents distinction in your Runbook so the rest of the day is grounded.

   ```text
   Built-in Copilot: assistant across Word/Excel/PowerPoint/Outlook/Teams + Copilot Chat, per-user licensed.
   Agents: scoped, purpose-built assistants you create (Copilot Studio / agent builder), often pay-as-you-go.
   ```

2. Compare the two licensing models and record when each fits.

   ```text
   Monthly per-user Microsoft 365 Copilot: predictable cost for broad daily use in the apps.
   Pay-as-you-go (metered): agents/consumption billed to an Azure subscription; fits variable or pilot agent use.
   ```

3. Open the Copilot admin surface in the Microsoft 365 admin center and review the tenant's Copilot status, settings and available licences.

   ```text
   Microsoft 365 admin center -> Copilot -> Overview / Settings
   Microsoft 365 admin center -> Billing -> Licenses -> Microsoft 365 Copilot
   ```

4. Confirm prerequisites for Copilot. Note the base licensing Copilot requires and that your Domain 1-2 hardening (identity, labels, DLP, oversharing) is the real prerequisite for a safe rollout.

   ```text
   Prereqs: supported Microsoft 365 base license + Microsoft 365 Copilot add-on; Entra ID; and (best practice) the governance you built in Labs 3-13.
   ```

5. Assign Microsoft 365 Copilot licences to the pilot group using group-based licensing, so entitlement follows membership. If no Copilot licences exist, walk through the assignment surface and document the exact steps.

   ```text
   Microsoft 365 admin center -> Teams & groups -> Copilot Pilot -> Licenses (or Entra -> Groups -> Copilot Pilot -> Licenses)
   Assign: Microsoft 365 Copilot
   ```

6. Verify the assignment. Confirm a pilot user shows the Copilot licence, and (if live) that Copilot now appears in their apps.

   ```text
   Microsoft 365 admin center -> Users -> Active users -> (pilot user) -> Licenses and apps -> Microsoft 365 Copilot = on
   PowerShell: Get-MgUserLicenseDetail -UserId <pilot-user> | ? {$_.SkuPartNumber -like '*COPILOT*'}
   ```

7. Decide the rollout ring. Confirm the pilot group is the first ring and document the criteria to expand to the next ring (adoption, no DLP incidents, oversharing clean).

   ```text
   Rollout rings: Ring 0 = Copilot Pilot -> Ring 1 = a business unit -> Org-wide, gated on adoption + clean DLP/oversharing.
   ```

8. Record the licensing decision in your Runbook: the Copilot-vs-agents and monthly-vs-PAYG choices, the licences assigned to the pilot group, and the ring plan.

   ```text
   Log: Lab 14 — Copilot licensing model chosen; Copilot add-on assigned to Copilot Pilot via group-based licensing; staged ring plan documented
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when your Runbook clearly distinguishes built-in Copilot from agents and monthly from pay-as-you-go licensing, Microsoft 365 Copilot is assigned to the pilot group (or the assignment path is documented step-by-step), and you can verify a pilot user's Copilot entitlement.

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

- **Previous:** [Lab 13 — eDiscovery, SharePoint Advanced Management and Data Access Governance](../lab13-ediscovery-sharepoint-advanced-management-and-data/README.md)
- **Next:** [Lab 15 — Configure Copilot Features and Manage Billing Policies](../lab15-configure-copilot-features-and-manage-billing/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
