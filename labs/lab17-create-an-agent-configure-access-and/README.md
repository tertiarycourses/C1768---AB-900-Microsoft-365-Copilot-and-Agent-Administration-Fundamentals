# Lab 17 — Create an Agent, Configure Access and Run It Through Approval

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 04:** Microsoft 365 Copilot and Agent Administration

## Objective

Build a scoped agent with instructions, knowledge and actions, configure who may use it, and take it through the approval process.

## Context

This is the build lab of Domain 3. You create a first custom agent for a real task from the scenario — for example an agent that answers questions from the firm's approved engagement templates and policies — giving it clear instructions, a scoped knowledge source, and only the actions it needs. Crucially, you scope who may use it and run it through the approval process, because an ungoverned agent that anyone can build and publish is exactly the risk this course exists to prevent. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A working, scoped agent (instructions + grounded knowledge + least-privilege actions), user-access configured to the pilot group, and the agent submitted through the approval process.

**Tools used:** Copilot Studio / agent builder, agent instructions and knowledge, actions, user access controls, agent approval workflow

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Confirm who is allowed to build agents. In the admin controls, check that agent creation is limited to authorised users (not everyone), matching least privilege.

   ```text
   Microsoft 365 admin center -> Copilot -> Settings/Agents -> who can create/build agents
   Copilot Studio admin controls -> environment and maker permissions
   ```

2. Define the agent's job in one line before building — scope is what keeps an agent reliable and safe.

   ```text
   Agent purpose: 'Engagement Assistant — answers staff questions using only the firm's approved engagement templates and policy library.'
   ```

3. Create the agent in Copilot Studio / the agent builder, and give it clear instructions (role, what it may and may not do, tone, and a refusal rule for out-of-scope questions).

   ```text
   Copilot Studio -> Create -> New agent (or Copilot -> agent builder)
   Instructions: role = engagement assistant; answer only from provided knowledge; if unknown, say so and point to the policy owner.
   ```

4. Add a scoped knowledge source — a specific SharePoint site or document library — NOT the whole tenant, so the agent grounds only on approved content.

   ```text
   Agent -> Knowledge -> add source
   Scope: the 'Client Engagements' policy library (a specific site/library), not 'all of SharePoint'.
   ```

5. Add only the actions the agent needs, if any, and avoid write or high-privilege actions for a first agent. Prefer read-only grounding.

   ```text
   Agent -> Actions -> add only what is required (ideally none/read-only for v1)
   Avoid actions that send mail or modify records in a first agent.
   ```

6. Test the agent in the maker canvas. Ask an in-scope question and confirm a grounded answer, then an out-of-scope question and confirm it refuses or defers.

   ```text
   Copilot Studio -> Test
   In-scope: 'What are the standard deliverables in our audit engagement letter?' -> grounded answer
   Out-of-scope: 'What is the CEO's salary?' -> refusal/defer
   ```

7. Configure user access so only the pilot group can use the agent, keeping the blast radius small.

   ```text
   Agent -> Share / Access -> add Copilot Pilot only (not the whole organisation)
   ```

8. Submit the agent through the approval process before it goes to users, so an admin reviews and approves it. Note who the approver is and what they check.

   ```text
   Publish/Submit for admin approval
   Microsoft 365 admin center -> Copilot -> Agents -> Pending approval -> (approver reviews scope, knowledge, actions, access) -> Approve
   (Enable agent submission/approval in Copilot settings if not already on.)
   ```

9. Record the agent in your Runbook: its purpose and scope, its knowledge source and actions, who may use it, and that it passed approval.

   ```text
   Log: Lab 17 — 'Engagement Assistant' agent built with scoped knowledge, read-only, shared to Copilot Pilot only, and approved via the agent approval process
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when your agent answers an in-scope question from its scoped knowledge and refuses an out-of-scope one, access is limited to the pilot group, and the agent has been taken through the approval process rather than published ungoverned.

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

- **Previous:** [Lab 16 — Copilot Analytics, Adoption and Prompt Management](../lab16-copilot-analytics-adoption-and-prompt-management/README.md)
- **Next:** [Lab 18 — Monitor Agent Usage, Operational Insights and Lifecycle](../lab18-monitor-agent-usage-operational-insights-and/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
