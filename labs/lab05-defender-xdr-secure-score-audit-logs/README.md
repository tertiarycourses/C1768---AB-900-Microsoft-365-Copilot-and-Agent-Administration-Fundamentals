# Lab 5 — Defender XDR, Secure Score, Audit Logs, PIM and App Registrations

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 01:** Microsoft 365 Core Services, Identity and Security

## Objective

Read the tenant's threat-protection and identity posture, make admin roles just-in-time with PIM, and inspect how apps and agents are granted permissions.

## Context

This lab rounds out Domain 1 by touching the tools you use to watch and tighten the tenant. You open Microsoft Defender XDR to see threat protection correlated in one portal, read the Identity Secure Score and action one recommendation to raise it, and search the unified audit log so you can answer 'who did what'. Then you apply least privilege to administration itself with Privileged Identity Management, and finally inspect app registrations and enterprise applications — the exact mechanism by which agents will later be granted access to tenant data. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

An improved Identity Secure Score action, an audit-log search result, an admin role made eligible-not-permanent in PIM, and a documented review of an app's granted permissions.

**Tools used:** Microsoft Defender portal, Identity Secure Score, Microsoft Purview Audit, Entra PIM, app registrations, enterprise applications

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Open the Microsoft Defender portal and get oriented. Look at the Incidents & alerts and the coverage across identity, endpoints, email and cloud apps — this is the single pane for Defender XDR.

   ```text
   Microsoft Defender portal: https://security.microsoft.com
   -> Incidents & alerts -> Incidents
   ```

2. Open the Identity Secure Score and read your current percentage and the top recommended actions. This score measures how many recommended identity protections are actually in place.

   ```text
   Microsoft Entra admin center -> Identity Secure Score
   (or Defender portal -> Secure Score for the broader Microsoft Secure Score)
   ```

3. Action one recommendation to raise the score — for example confirming that MFA is required for admins (which your Lab 4 policy supports) or that legacy authentication is blocked. Note the score change.

   ```text
   Identity Secure Score -> (an improvement action) -> follow the remediation -> mark/observe status
   Example: 'Require MFA for administrative roles' or 'Block legacy authentication'
   ```

4. Search the unified audit log so you can answer accountability questions. In Microsoft Purview open Audit and run a search over the last 24 hours for admin activity, then open one record.

   ```text
   Microsoft Purview portal: https://purview.microsoft.com -> Audit
   Date range: last 24 hours
   Activities: e.g. 'Added member to group' / 'Assigned license'
   Run search -> open a record to see who, what, when
   ```

5. Apply least privilege to administration with Privileged Identity Management. Make an admin role eligible rather than permanently active, so it must be activated just-in-time with justification.

   ```text
   Entra admin center -> Identity governance -> Privileged Identity Management -> Microsoft Entra roles -> Roles
   Select a role (e.g. a scoped admin) -> Add assignments -> Assignment type: Eligible
   (Requires Entra ID P2)
   ```

6. Experience just-in-time elevation. As the assigned user, activate the eligible role for a limited time with a justification, and confirm the activation is recorded.

   ```text
   Entra admin center -> PIM -> My roles -> Eligible assignments -> Activate
   Set duration and justification -> Activate
   ```

7. Inspect how applications are granted access — the foundation for how agents reach data. Open App registrations and Enterprise applications in Entra and read one app's API permissions, distinguishing delegated (as the user) from application (as itself) permissions.

   ```text
   Entra admin center -> Applications -> App registrations -> (an app) -> API permissions
   Entra admin center -> Applications -> Enterprise applications -> (an app) -> Permissions
   Delegated = acts as the signed-in user; Application = acts as itself, tenant-wide
   ```

8. Review who can consent to apps, since over-broad consent is how a rogue app or agent gains data access. Check the user consent settings and note whether admin consent is required.

   ```text
   Entra admin center -> Enterprise applications -> Consent and permissions -> User consent settings
   Recommended: users can consent only to low-risk, verified-publisher permissions; else require admin consent
   ```

9. Record the posture in your Runbook: your Secure Score and the action you took, the audit search you can now run, the role you made eligible in PIM, and the app-consent stance for the tenant.

   ```text
   Log: Lab 5 — Secure Score baseline + 1 action; audit search validated; admin role set Eligible in PIM; user app-consent restricted to verified publishers
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when you have raised or confirmed one Identity Secure Score action, returned an admin activity from an audit-log search, made an admin role Eligible in PIM and activated it just-in-time, and can explain the difference between delegated and application permissions for an app or agent.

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

- **Previous:** [Lab 4 — Harden Identity — Entra ID, MFA and Conditional Access](../lab04-harden-identity-entra-id-mfa-and/README.md)
- **Next:** [Lab 6 — Tour Microsoft Purview and Classify Your Data](../lab06-tour-microsoft-purview-and-classify-your/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
