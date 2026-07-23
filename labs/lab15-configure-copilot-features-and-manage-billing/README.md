# Lab 15 — Configure Copilot Features and Manage Billing Policies

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 04:** Microsoft 365 Copilot and Agent Administration

## Objective

Configure which Copilot features users get, and set up a pay-as-you-go billing policy for metered agent consumption.

## Context

With licences assigned, you now decide what Copilot actually does in your tenant and how metered usage is paid for. You review the configurable Copilot features — capabilities such as Researcher and Analyst, web search grounding, and which agents users may access — and set them to match your governance stance. Then you set up the commercial plumbing for pay-as-you-go: linking an Azure subscription and creating a billing policy that scopes who may incur metered agent cost, so consumption never runs unbounded. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A configured Copilot feature set (e.g. Researcher/Analyst and web-search grounding decisions) and a pay-as-you-go billing policy scoping metered consumption to defined users.

**Tools used:** Microsoft 365 admin center (Copilot settings), Copilot feature controls, Azure subscription, pay-as-you-go billing policy

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Review the configurable Copilot features in the admin center and record which you will enable for the pilot.

   ```text
   Microsoft 365 admin center -> Copilot -> Settings
   Examples: Copilot web search grounding on/off; access to specific agents; Researcher and Analyst availability
   ```

2. Decide and set web-search grounding. Choose whether Copilot may ground answers on the web for the pilot, aligning with your data-governance posture, and apply the setting.

   ```text
   Copilot -> Settings -> Web search (Bing) grounding -> set per your policy
   (Off = answers only from tenant + model; On = also public web.)
   ```

3. Decide availability of the built-in reasoning agents (Researcher and Analyst) for the pilot, and note the rationale.

   ```text
   Copilot -> Settings / Agents -> Researcher, Analyst -> enable for pilot (or hold) with a documented reason
   ```

4. Turn to billing for agents. Confirm an Azure subscription is available (or create a trial/pay-as-you-go subscription) to receive metered consumption charges.

   ```text
   Azure portal -> Subscriptions -> confirm/create a subscription for metered Copilot/agent consumption
   ```

5. Create a pay-as-you-go billing policy that scopes who can incur metered cost, so only intended users/agents consume against the subscription.

   ```text
   Microsoft 365 admin center -> Copilot -> Billing / Setup -> create billing policy
   Link the Azure subscription; scope the policy to Copilot Pilot (and/or specific agents)
   ```

6. Confirm the scope. Verify the billing policy applies to the pilot group and not the whole tenant, so consumption is bounded during the pilot.

   ```text
   Copilot -> Billing -> (policy) -> Assigned to: Copilot Pilot -> confirm scope
   ```

7. Document a cost guardrail. Note where you would monitor consumption and what threshold would trigger review, so metered agent use cannot surprise finance.

   ```text
   Guardrail: review metered consumption weekly during pilot; investigate if it exceeds the agreed pilot budget.
   ```

8. Record the configuration in your Runbook: the Copilot features enabled/disabled and why, the Azure subscription linked, and the billing policy scope and guardrail.

   ```text
   Log: Lab 15 — Copilot features configured for pilot (web grounding, Researcher/Analyst decisions); PAYG billing policy linked to Azure and scoped to Copilot Pilot with a weekly cost review
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when Copilot feature settings are configured deliberately for the pilot with documented reasons, a pay-as-you-go billing policy is linked to an Azure subscription and scoped to the pilot group (not the whole tenant), and your Runbook records a consumption guardrail.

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

- **Previous:** [Lab 14 — Copilot vs Agents, Licensing Models and Assigning Licenses](../lab14-copilot-vs-agents-licensing-models-and/README.md)
- **Next:** [Lab 16 — Copilot Analytics, Adoption and Prompt Management](../lab16-copilot-analytics-adoption-and-prompt-management/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
