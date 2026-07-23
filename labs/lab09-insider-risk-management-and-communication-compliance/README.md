# Lab 9 — Insider Risk Management and Communication Compliance

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 02:** Microsoft Purview — Information Protection and Data Loss Prevention

## Objective

Stand up an Insider Risk Management policy and a Communication Compliance policy, and review their alerts within least-privilege boundaries.

## Context

Some data risk comes not from outside attackers but from insiders — a departing employee taking client files, or inappropriate messages that create compliance exposure. In this lab you configure two Purview solutions that address this: Insider Risk Management, which uses pseudonymised signals to detect risky activity like data exfiltration, and Communication Compliance, which detects non-compliant messages across Teams and Outlook. You also see how Purview role groups keep investigators to least privilege, so monitoring never becomes surveillance. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

An Insider Risk policy (e.g. data theft by departing users), a Communication Compliance policy, and a documented review of their alerts under scoped roles.

**Tools used:** Microsoft Purview Insider Risk Management, Communication Compliance, role groups, pseudonymisation, alerts

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Confirm prerequisites and roles. Insider Risk and Communication Compliance are premium solutions; confirm your licensing, and note that they use dedicated role groups so only authorised investigators see cases.

   ```text
   Purview -> Insider Risk Management (requires premium/E5 compliance)
   Role groups: Insider Risk Management (Analysts/Investigators); Communication Compliance
   ```

2. Set Insider Risk settings, including privacy. Turn on the settings and confirm pseudonymisation of usernames, so analysts see risk before identity — the privacy-by-design default.

   ```text
   Purview -> Insider Risk Management -> Settings
   Privacy: 'Show anonymized versions of usernames' (pseudonymisation) = on
   Enable the analytics/indicators you need
   ```

3. Create an Insider Risk policy from a template that fits the scenario — for example detecting potential data theft by departing users, which links to HR-signalled leavers.

   ```text
   Insider Risk Management -> Policies -> Create policy
   Template: 'Data theft by departing users' (or 'Data leaks')
   Select users/groups in scope and the indicators (e.g. downloads, USB copy, external share)
   ```

4. Review how Insider Risk surfaces work. Open Alerts and, if any exist, an example case, noting the triage flow: alert -> case -> investigation, all under pseudonymised identities until escalation.

   ```text
   Insider Risk Management -> Alerts / Cases
   (Alerts populate as scoped activity occurs; review the triage flow.)
   ```

5. Create a Communication Compliance policy to detect non-compliant messages. Use a template (offensive language, or sensitive information in messages) scoped to reviewers.

   ```text
   Purview -> Communication Compliance -> Policies -> Create policy
   Template: 'Detect inappropriate text' or 'Monitor for sensitive info'
   Scope: users/groups; Reviewers: a named reviewer
   Channels: Teams, Exchange
   ```

6. Review Communication Compliance alerts and the reviewer actions available (resolve, escalate, notify), noting that reviewers only see what their policy scopes.

   ```text
   Communication Compliance -> Policies -> (policy) -> Pending / alerts
   Reviewer actions: Resolve, Escalate, Tag, Notify
   ```

7. Verify least privilege with role groups. Confirm that a user not in the Insider Risk or Communication Compliance role groups cannot open those cases — the compliance boundary that keeps monitoring lawful.

   ```text
   Purview -> Roles & scopes -> Role groups
   Confirm only members of the relevant role group can access cases/alerts
   ```

8. Record the risk posture in your Runbook: the Insider Risk policy and that identities are pseudonymised, the Communication Compliance policy and its reviewer, and the role groups that scope access.

   ```text
   Log: Lab 9 — Insider Risk 'departing users' policy live with pseudonymisation on; Communication Compliance policy with named reviewer; access limited to scoped role groups
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when an Insider Risk policy and a Communication Compliance policy both exist and are scoped to the right users and reviewers, pseudonymisation is on for Insider Risk, and you can explain how role groups keep an unauthorised user out of the cases.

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

- **Previous:** [Lab 8 — Data Loss Prevention Policies and Alerts](../lab08-data-loss-prevention-policies-and-alerts/README.md)
- **Next:** [Lab 10 — Retention Policies and Data Lifecycle Management](../lab10-retention-policies-and-data-lifecycle-management/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
