# Lab 18 — Monitor Agent Usage, Operational Insights and Lifecycle

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 04:** Microsoft 365 Copilot and Agent Administration

## Objective

Monitor an agent's usage, cost and health, and manage its full lifecycle — update, restrict and retire — so agents stay governed after launch.

## Context

An agent is a service, not a one-off build, so this final lab is about running it responsibly for the long term. You open the operational insights for your agent to see its usage, cost and health, and decide what 'healthy' looks like. Then you walk the rest of the lifecycle: publishing an update, restricting or disabling an agent that misbehaves, and retiring one that is no longer needed. You close the course by assembling your Copilot Administration Runbook into a rollout pack. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

An agent-monitoring review (usage, cost, health), a practised lifecycle action (update and restrict/retire), and a completed Copilot Administration Runbook assembled into a rollout pack.

**Tools used:** Copilot/agent operational insights, usage and cost monitoring, agent lifecycle (publish, update, restrict, retire), Copilot Administration Runbook

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Open the operational insights for agents and read your agent's usage — sessions, active users and top questions — so you know whether it is actually used.

   ```text
   Microsoft 365 admin center -> Copilot -> Agents -> (your agent) -> Insights / Usage
   (or Copilot Studio -> Analytics for the agent)
   ```

2. Review agent cost against the pay-as-you-go billing policy from Lab 15, confirming metered consumption is within the pilot guardrail.

   ```text
   Copilot -> Billing / consumption reports -> filter to the agent
   Compare against the weekly guardrail set in Lab 15.
   ```

3. Assess agent health and quality. Review unanswered or deflected questions and any error signals, and note one improvement to the agent's instructions or knowledge.

   ```text
   Agent analytics -> unresolved/deflected questions, satisfaction, errors
   Improvement: e.g. add a missing policy doc to knowledge, or tighten the refusal instruction.
   ```

4. Publish an update. Make the improvement to instructions or knowledge and re-publish, showing that updates are versioned and go through the same controls.

   ```text
   Copilot Studio -> edit the agent -> Publish (new version)
   Confirm the update reaches only the scoped Copilot Pilot users.
   ```

5. Practise restricting an agent. Disable or restrict access to the agent as you would if it misbehaved, then re-enable it — the control you need for incident response.

   ```text
   Agent -> Access/Settings -> disable or restrict to a smaller group -> confirm users lose access -> re-enable
   ```

6. Practise retiring an agent. Walk through removing/retiring an agent that is no longer needed, so ungoverned, forgotten agents do not accumulate.

   ```text
   Microsoft 365 admin center -> Copilot -> Agents -> (an agent) -> Remove/Retire
   Document: owner sign-off, knowledge handling, and communication before retirement.
   ```

7. Define the ongoing agent governance cadence in your Runbook, so every agent is reviewed on a schedule rather than left to drift.

   ```text
   Cadence: monthly agent review — usage, cost, health, access still appropriate, retire if unused for N months.
   ```

8. Assemble the rollout pack. Consolidate your Copilot Administration Runbook: tenant/identity hardening, data governance, oversharing remediation, Copilot licensing and configuration, adoption, and the agent's build/approval/monitoring record.

   ```text
   Runbook contents: Labs 1-5 identity+security; 6-9 information protection; 10-13 governance+oversharing; 14-16 Copilot licensing+adoption; 17-18 agent build+lifecycle.
   ```

9. Record the close-out in your Runbook: the agent's monitoring baseline, the lifecycle actions you practised, the governance cadence, and that the rollout pack is complete.

   ```text
   Log: Lab 18 — agent usage/cost/health reviewed; update published; restrict and retire practised; monthly agent-governance cadence set; Copilot Administration Runbook assembled as the rollout pack
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when you can read your agent's usage, cost and health, you have published an update and practised restricting and retiring an agent, you have set a recurring agent-governance cadence, and your Copilot Administration Runbook is assembled as a complete rollout pack covering all four days.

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

- **Previous:** [Lab 17 — Create an Agent, Configure Access and Run It Through Approval](../lab17-create-an-agent-configure-access-and/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
