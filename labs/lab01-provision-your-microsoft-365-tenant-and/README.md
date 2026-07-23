# Lab 1 — Provision Your Microsoft 365 Tenant and Map the Admin Centers

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 01:** Microsoft 365 Core Services, Identity and Security

## Objective

Establish an administrable Microsoft 365 tenant, tour the core admin centers, and map the objects and services each one owns.

## Context

This is the foundation lab, and the tenant you set up here is the one you harden for the next four days. First you get a real Microsoft 365 tenant you can administer — a free E5 trial or a Developer Program sandbox — and confirm you hold an administrator role. Then you tour the five admin centers you will live in (Microsoft 365, Exchange, SharePoint, Teams and Entra) and learn which objects each one owns, because knowing where a setting lives is half of administration. Finally you start your Copilot Administration Runbook, the record every later lab writes into. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A signed-in, administrable Microsoft 365 tenant; a one-page map of the five admin centers and the objects each owns; and a started Copilot Administration Runbook.

**Tools used:** Microsoft 365 admin center, Exchange admin center, SharePoint admin center, Teams admin center, Microsoft Entra admin center, Microsoft Graph PowerShell

## Before You Start

- You can sign up for a Microsoft 365 E5 trial or join the Microsoft 365 Developer Program for a sandbox tenant.
- You will hold a Global Administrator (or equivalently privileged) role in that tenant.
- Optional: the Microsoft Graph PowerShell SDK is installed for the verification steps.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Get an administrable Microsoft 365 tenant. Preferred: your own. Fallback: sign up for a free Microsoft 365 E5 trial, or join the Microsoft 365 Developer Program for a sandbox pre-loaded with sample users and data. Sign in at the admin center with your administrator account.

   ```text
   Microsoft 365 admin center: https://admin.microsoft.com
   Microsoft 365 Developer Program: https://developer.microsoft.com/microsoft-365/dev-program
   Use an account dedicated to this course — never a shared production admin login.
   ```

2. Confirm your account actually holds administrative rights. In the Microsoft 365 admin center open Users, then Active users, select your account and read its assigned roles. You need Global Administrator (or the more scoped roles the labs call out) to complete the course.

   ```text
   Microsoft 365 admin center -> Users -> Active users -> (your account) -> Roles
   Expected: Global Administrator, or the equivalent scoped admin roles
   ```

3. Open each admin center once from the app launcher or the left-hand 'Show all' menu, and note the direct URL of each. These five portals are where every setting in this course lives.

   ```text
   Microsoft 365 admin center : https://admin.microsoft.com
   Exchange admin center    : https://admin.exchange.microsoft.com
   SharePoint admin center  : https://<tenant>-admin.sharepoint.com
   Teams admin center       : https://admin.teams.microsoft.com
   Microsoft Entra admin center : https://entra.microsoft.com
   ```

4. Build a one-line 'who owns what' map in your Runbook. For each admin center, write the primary objects it owns, so that later you always know where to go.

   ```text
   Microsoft 365 admin center : users, groups, licenses, tenant-wide settings, service health
   Exchange admin center    : mailboxes, mail flow, transport rules
   SharePoint admin center  : sites, sharing controls, Data Access Governance
   Teams admin center       : teams, meeting and messaging policies
   Entra admin center       : identities, roles, authentication, Conditional Access
   ```

5. Look at the core objects themselves. In the Microsoft 365 admin center, open Users and then Teams & groups, and note how a user, a group, a license and a group-owned site/team are distinct objects that policies later target.

   ```text
   Microsoft 365 admin center -> Users -> Active users
   Microsoft 365 admin center -> Teams & groups -> Active teams & groups
   ```

6. Create a pilot group you will reuse all course. Make a security group named 'Copilot Pilot' and add two or three test users to it. Later labs assign licenses, Conditional Access and Copilot to this group rather than to individuals.

   ```text
   Microsoft 365 admin center -> Teams & groups -> Active teams & groups -> Add a group
   Type: Security
   Name: Copilot Pilot
   Members: 2-3 test users
   ```

7. Optional but recommended: connect with Microsoft Graph PowerShell and read the tenant back, so you have a scriptable way to verify settings in later labs.

   ```text
   Install-Module Microsoft.Graph -Scope CurrentUser
   Connect-MgGraph -Scopes "User.Read.All","Group.Read.All","Organization.Read.All"
   Get-MgOrganization | Format-List DisplayName, Id
   Get-MgGroup -Filter "displayName eq 'Copilot Pilot'" | Format-List DisplayName, Id
   ```

8. Start your Copilot Administration Runbook as a document you keep open for the whole course. Record the tenant name and ID, your admin account, the admin-center map, and the Copilot Pilot group. Every lab from here adds a dated entry.

   ```text
   COPILOT ADMINISTRATION RUNBOOK
   Tenant: <tenant name>   Tenant ID: <guid>
   Admin account: <YOUR_ADMIN_UPN>
   Admin centers: (the map from the step above)
   Pilot group: Copilot Pilot (<group id>)
   Log: Lab 1 — tenant provisioned and admin centers mapped
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when you can sign in to all five admin centers, your account shows an administrator role, the 'Copilot Pilot' security group exists with members, and your Runbook records the tenant details and the admin-center-to-object map.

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

- **Next:** [Lab 2 — Licensing and Feature Accessibility](../lab02-licensing-and-feature-accessibility/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
