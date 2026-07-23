# Lab 8 — Data Loss Prevention Policies and Alerts

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 02:** Microsoft Purview — Information Protection and Data Loss Prevention

## Objective

Create a DLP policy that detects and stops sensitive data from leaving, validate it in test mode, then enforce it and triage its alerts.

## Context

Labels classify data; Data Loss Prevention keeps it from walking out the door. In this lab you build a DLP policy that watches for your organisation's sensitive information across Exchange, SharePoint, OneDrive and Teams, and blocks or warns when someone tries to share it externally. As with Conditional Access, you start in test mode with policy tips before you enforce, so you learn the impact without disrupting users. Then you trigger a match and triage it from the DLP alert dashboard. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A DLP policy protecting a sensitive information type, first run in simulation/test mode then enforced, plus a triaged DLP alert.

**Tools used:** Microsoft Purview Data Loss Prevention, DLP policy locations, conditions and actions, policy tips, DLP alerts

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. State the DLP intent in one line before building — what data, which locations, what action — so the policy is testable.

   ```text
   Intent: If content contains a Highly Confidential label OR a credit-card/NRIC number, block sharing it with people outside the organisation, and alert.
   ```

2. Create the DLP policy from a template or custom, and choose the locations to protect. Include Exchange, SharePoint, OneDrive and Teams for tenant-wide coverage.

   ```text
   Purview -> Data Loss Prevention -> Policies -> Create policy
   Template: Custom (or a financial/privacy template)
   Locations: Exchange email, SharePoint sites, OneDrive accounts, Teams chat and channel messages
   ```

3. Define the rule conditions. Match on your sensitive information type and/or the 'Highly Confidential' sensitivity label, so the policy protects both pattern-detected and labelled content.

   ```text
   Rule -> Conditions:
     Content contains: Sensitive info types -> (your SITs)
     OR Content contains: Sensitivity labels -> Highly Confidential
   ```

4. Set the actions and user experience. Restrict access / block sharing with people outside the organisation, show a policy tip, and allow an override with business justification where appropriate.

   ```text
   Actions: Restrict access or block sharing to people outside your organization
   User notifications: on (policy tip)
   User overrides: allow with justification (optional) or block outright for the top tier
   Incident reports/alerts: on
   ```

5. Turn the policy on in test mode with policy tips, not enforced. This shows users the tip and logs matches without actually blocking, so you can measure impact.

   ```text
   Policy mode: Test it out first (turn on policy tips)
   Save
   ```

6. Trigger a match. As a pilot user, try to share a document containing the sensitive data (or the Highly Confidential label) with an external address, and observe the policy tip in test mode.

7. Review the match in the DLP alerts dashboard and open the alert to see the matched content, the rule that fired, and the user action.

   ```text
   Purview -> Data Loss Prevention -> Alerts -> open the alert
   Read: policy/rule matched, sensitive info detected, user, action taken
   ```

8. Enforce the policy once the test looks right. Switch the mode to On (enforce), then repeat the external-share attempt and confirm it is now blocked.

   ```text
   Policy -> Edit -> Mode: On (enforce the policy) -> Save
   Retry external share: expect it to be blocked with the policy tip
   ```

9. Tune one false positive to practise reducing noise — for example narrowing a condition or raising the instance count so ordinary content stops matching.

   ```text
   Rule -> Conditions -> adjust instance count / add exceptions -> Save
   ```

10. Record the DLP posture in your Runbook: the policy scope, the conditions, that it was validated in test mode before enforcement, and where its alerts are triaged.

   ```text
   Log: Lab 8 — DLP policy blocks external sharing of Highly Confidential/SIT content across Exchange/SPO/OneDrive/Teams; tested then enforced; alerts triaged in Purview DLP Alerts
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when your DLP policy shows a policy tip in test mode, an external share of protected content is blocked once enforced, and you have opened a DLP alert and read which rule fired, on what content and what action was taken.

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

- **Previous:** [Lab 7 — Create and Publish Sensitivity Labels](../lab07-create-and-publish-sensitivity-labels/README.md)
- **Next:** [Lab 9 — Insider Risk Management and Communication Compliance](../lab09-insider-risk-management-and-communication-compliance/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
