# Lab 10 — Retention Policies and Data Lifecycle Management

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 03:** Data Governance, Copilot Data Access and Oversharing Control

## Objective

Configure retention so content is kept as long as it is needed and deleted when it is not, using both policies and retention labels.

## Context

Governance is not only about protecting data — it is also about not keeping it forever. Retention reduces the surface Copilot can reach: content that has been disposed of cannot be surfaced. In this lab you create a retention policy across the main workloads, then a retention label with disposition review for a specific record type, and publish it. You see how Data Lifecycle Management turns a blunt keep-everything approach into a per-item lifecycle with defensible deletion. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A retention policy spanning Exchange, SharePoint, OneDrive and Teams, plus a published retention label with disposition review for a records category.

**Tools used:** Microsoft Purview Data Lifecycle Management, retention policies, retention labels, disposition review

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Decide the retention intent before configuring, in one line per data type, so the policy is defensible.

   ```text
   Intent: keep client engagement records 7 years then dispose with review; keep Teams chat 1 year then delete.
   ```

2. Create a retention policy across workloads. In Data Lifecycle Management, create a policy that retains content for a set period across Exchange, SharePoint, OneDrive and Teams.

   ```text
   Purview -> Data Lifecycle Management -> Policies -> Retention policies -> New
   Locations: Exchange mailboxes, SharePoint sites, OneDrive accounts, Teams channel/chat
   Retain for: e.g. 1 year, then (retain and delete / delete)
   ```

3. Create a retention label for a specific record type that needs a longer, reviewed lifecycle — for example client engagement records kept seven years.

   ```text
   Purview -> Data Lifecycle Management -> Labels -> Create a label
   Retention: retain 7 years from when labelled/created
   At end of period: Trigger a disposition review
   ```

4. Add a disposition reviewer so deletion is a decision, not an accident. Assign a reviewer to the label's disposition stage.

   ```text
   Retention label -> Disposition review -> add reviewer(s)
   (Reviewers act at the Records Management / Disposition surface.)
   ```

5. Publish the retention label so users and sites can apply it. Publish it to the Client Engagements site and the pilot users.

   ```text
   Purview -> Data Lifecycle Management -> Label policies -> Publish labels
   Labels: the 7-year engagement-records label
   Locations: Client Engagements site; Copilot Pilot users
   ```

6. Apply the label to a document as a user and confirm the retention now governs that item.

   ```text
   Client Engagements site -> a document -> Retention/Apply label -> engagement-records label
   ```

7. Explain the Copilot link in your Runbook: retention shrinks what exists to be surfaced, and disposition review means sensitive records are removed on a schedule rather than lingering where Copilot could reach them.

   ```text
   Note: disposed content cannot be surfaced by Copilot; retention is part of reducing Copilot's data surface.
   ```

8. Record the lifecycle in your Runbook: the retention policy scope and period, the retention label and its disposition review, and where the label is published.

   ```text
   Log: Lab 10 — retention policy across all four workloads; 7-year engagement-records label with disposition review published to Client Engagements
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when a retention policy applies across Exchange, SharePoint, OneDrive and Teams, a retention label with disposition review is published and applied to a document, and you can explain how retention and disposition reduce the data surface Copilot can reach.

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

- **Previous:** [Lab 9 — Insider Risk Management and Communication Compliance](../lab09-insider-risk-management-and-communication-compliance/README.md)
- **Next:** [Lab 11 — How Copilot Accesses Data — Graph, Permissions and the Oversharing Risk](../lab11-how-copilot-accesses-data-graph-permissions/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
