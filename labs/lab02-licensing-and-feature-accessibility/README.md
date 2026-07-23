# Lab 2 — Licensing and Feature Accessibility

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 01:** Microsoft 365 Core Services, Identity and Security

## Objective

Explain how license types govern which features appear, and assign and verify the licenses this course depends on.

## Context

A Microsoft 365 feature only exists for a user if their assigned license includes it — and this is the single most common reason an admin cannot find a setting a colleague can. In this lab you inventory the licenses in your tenant, see how a base license (such as Microsoft 365 E5) unlocks Entra ID P2, Defender and premium Purview, and how Microsoft 365 Copilot is a separate add-on on top of that. You then assign licenses to your pilot group and prove that feature access follows the license. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A license inventory for your tenant, licenses assigned to the pilot group by group-based licensing, and a documented map of which capability each license unlocks.

**Tools used:** Microsoft 365 admin center (Billing, Licenses), group-based licensing, Microsoft Graph PowerShell

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Inventory what you have. In the Microsoft 365 admin center open Billing, then Licenses, and list each subscription, how many seats it has and how many are assigned. This is the menu of features your tenant can actually grant.

   ```text
   Microsoft 365 admin center -> Billing -> Licenses
   ```

2. Map licenses to capabilities in your Runbook so you never hunt for a missing feature again. Record which base and add-on licenses unlock the tools this course uses.

   ```text
   Microsoft 365 E3/E5     : core Office, SharePoint, Teams, Exchange
   Entra ID P1/P2          : Conditional Access (P1), PIM & risky sign-ins (P2)
   Microsoft 365 E5 / add-ons : Defender XDR, premium Purview (Insider Risk, Comms Compliance, DSPM for AI)
   Microsoft 365 Copilot   : separate per-user add-on, required for Copilot in the apps
   SharePoint Advanced Management : oversharing reports and controls
   ```

3. Open one subscription and expand its service plans to see that a 'license' is really a bundle of individual services you can switch on or off per user.

   ```text
   Microsoft 365 admin center -> Billing -> Licenses -> (a subscription) -> ...or per user under Active users -> Licenses and apps
   ```

4. Assign licenses to the pilot group with group-based licensing, so membership drives entitlement instead of manual per-user assignment. Assign your base license to the Copilot Pilot group.

   ```text
   Microsoft 365 admin center -> Teams & groups -> Active teams & groups -> Copilot Pilot -> ... 
   (or Entra admin center -> Groups -> Copilot Pilot -> Licenses -> Assignments)
   Assign: Microsoft 365 E5 (or your base license)
   ```

5. Prove feature access follows the license. Sign in as a pilot user (or view their account) and confirm the licensed apps and services now appear; then look at an unlicensed test user and confirm the same feature is absent.

   ```text
   Microsoft 365 admin center -> Users -> Active users -> (pilot user) -> Licenses and apps
   Compare with an unlicensed user: the licensed services are missing
   ```

6. Locate where Microsoft 365 Copilot licenses live, so you know the assignment surface before Day 4. If you have Copilot licenses, note the seat count; if not, note that the Copilot labs will be configuration-and-document walkthroughs.

   ```text
   Microsoft 365 admin center -> Billing -> Licenses -> Microsoft 365 Copilot
   or Copilot admin surface: Microsoft 365 admin center -> Copilot
   ```

7. Verify license assignment in PowerShell so you have an auditable check. List the licenses (SKUs) in the tenant and confirm a pilot user is assigned.

   ```text
   Get-MgSubscribedSku | Select-Object SkuPartNumber, ConsumedUnits, @{n='Enabled';e={$_.PrepaidUnits.Enabled}}
   Get-MgUserLicenseDetail -UserId <pilot-user-UPN> | Select-Object SkuPartNumber
   ```

8. Record the outcome in your Runbook: the subscriptions held, what each unlocks, that the pilot group is licensed by group-based licensing, and whether Copilot licenses are available in your tenant.

   ```text
   Log: Lab 2 — license inventory captured; pilot group licensed via group-based licensing; Copilot add-on availability = <yes/no>
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when the Copilot Pilot group has a base license assigned by group-based licensing, a pilot user shows the licensed services while an unlicensed user does not, and your Runbook maps each license to the capabilities it unlocks.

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

- **Previous:** [Lab 1 — Provision Your Microsoft 365 Tenant and Map the Admin Centers](../lab01-provision-your-microsoft-365-tenant-and/README.md)
- **Next:** [Lab 3 — SharePoint Site Roles, Permissions and Sharing](../lab03-sharepoint-site-roles-permissions-and-sharing/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
