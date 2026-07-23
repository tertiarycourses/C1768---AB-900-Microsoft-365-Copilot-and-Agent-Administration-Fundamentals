# Lab 4 — Harden Identity — Entra ID, MFA and Conditional Access

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 01:** Microsoft 365 Core Services, Identity and Security

## Objective

Apply Zero Trust to sign-in by enforcing MFA through a Conditional Access policy and troubleshooting a blocked sign-in.

## Context

Copilot inherits your identity posture, so a weak sign-in is a weak Copilot. In this lab you put the Zero Trust principle 'verify explicitly' into practice: you review Entra authentication methods, then build a Conditional Access policy that requires multifactor authentication for your pilot users. You start it in report-only mode — the professional way to test a policy without locking anyone out — then enforce it, and finally read the sign-in logs to troubleshoot exactly why an access attempt was challenged or blocked. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A Conditional Access policy that enforces MFA for the pilot group, validated first in report-only mode, plus a documented sign-in-log troubleshooting walk-through.

**Tools used:** Microsoft Entra admin center, authentication methods, Conditional Access, sign-in logs, MFA

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Review the authentication methods available to your users. In the Entra admin center open the authentication methods policy and note which methods (Microsoft Authenticator, FIDO2, SMS) are enabled and for whom.

   ```text
   Entra admin center -> Protection -> Authentication methods -> Policies
   ```

2. State the Zero Trust intent for this policy in one line in your Runbook before you build anything: which users, which apps, what condition, what control. A policy you cannot state, you cannot troubleshoot.

   ```text
   Intent: For Copilot Pilot users, on all cloud apps, require multifactor authentication on every sign-in.
   ```

3. Create a Conditional Access policy targeting the pilot group. Assign users = Copilot Pilot, target resources = all cloud apps, and set the grant control to Require multifactor authentication.

   ```text
   Entra admin center -> Protection -> Conditional Access -> Policies -> New policy
   Name: CA01 - Require MFA for Copilot Pilot
   Users: Copilot Pilot
   Target resources: All cloud apps
   Grant: Require multifactor authentication
   ```

4. Turn the policy on in Report-only mode first, not On. Report-only evaluates the policy on real sign-ins and records what WOULD have happened, so you can confirm it before enforcing.

   ```text
   Enable policy: Report-only
   Save
   ```

5. Generate sign-ins and inspect the report-only result. Sign in as a pilot user, then open the sign-in logs and read the Report-only tab of that sign-in to confirm the MFA policy would apply.

   ```text
   Entra admin center -> Monitoring & health -> Sign-in logs -> (the sign-in) -> Report-only tab
   Expected: CA01 shows 'Report-only: would apply' with grant = MFA required
   ```

6. Enforce the policy. Set CA01 to On, then sign in again as a pilot user and complete the MFA prompt, proving the control now actually challenges the sign-in.

   ```text
   Conditional Access -> CA01 -> Enable policy: On -> Save
   Then sign in as a pilot user: expect an MFA prompt
   ```

7. Troubleshoot a blocked or challenged sign-in from the logs — the core Domain 1 skill. Open a sign-in event and read the Conditional Access tab to see exactly which policy applied and why, and the Basic info tab for the failure reason.

   ```text
   Entra admin center -> Sign-in logs -> (a failed/challenged sign-in)
   Conditional Access tab: which policies applied and the grant result
   Basic info tab: sign-in error code and failure reason (e.g. MFA required, MFA incomplete)
   ```

8. Use the Conditional Access what-if tool to predict policy impact without a real sign-in — the safe way to answer 'what will happen to this user on this app?'.

   ```text
   Entra admin center -> Conditional Access -> What If
   Select a user, an app and conditions -> Run -> read which policies would apply
   ```

9. Record the identity hardening in your Runbook: the policy name and scope, that it was validated in report-only before enforcement, and the troubleshooting path you used to read a sign-in.

   ```text
   Log: Lab 4 — CA01 requires MFA for Copilot Pilot; validated in report-only then enforced; sign-in troubleshooting via Sign-in logs -> Conditional Access tab
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when a pilot user is challenged for MFA by policy CA01, you validated the policy in report-only before enforcing it, and you can open a sign-in log entry and state which Conditional Access policy applied and why the sign-in was challenged or blocked.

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

- **Previous:** [Lab 3 — SharePoint Site Roles, Permissions and Sharing](../lab03-sharepoint-site-roles-permissions-and-sharing/README.md)
- **Next:** [Lab 5 — Defender XDR, Secure Score, Audit Logs, PIM and App Registrations](../lab05-defender-xdr-secure-score-audit-logs/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
