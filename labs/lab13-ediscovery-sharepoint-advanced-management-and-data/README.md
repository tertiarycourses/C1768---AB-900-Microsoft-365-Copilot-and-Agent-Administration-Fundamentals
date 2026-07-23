# Lab 13 — eDiscovery, SharePoint Advanced Management and Data Access Governance

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 03:** Data Governance, Copilot Data Access and Oversharing Control

## Objective

Run an eDiscovery content search, and use SharePoint Advanced Management and Data Access Governance to find and remediate the tenant's worst oversharing.

## Context

This lab closes Domain 2 with the heavy machinery for finding data and finding exposure at scale. You run an eDiscovery content search to locate content across the tenant — the same capability used for investigations and legal holds. Then you use SharePoint Advanced Management and the Data Access Governance reports to surface the sites and files most exposed by broad permissions, and remediate the worst, so that when Copilot is switched on in Domain 3 it has nothing it should not find. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

An eDiscovery content search with results, a Data Access Governance report reviewed, and a remediation applied to the most over-permissioned site (e.g. restricted access or a policy).

**Tools used:** Microsoft Purview eDiscovery, content search, SharePoint Advanced Management, Data Access Governance reports, Restricted Access Control

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Run an eDiscovery content search to locate content across the tenant. Create a search with keywords or a sensitive info type across SharePoint, OneDrive and Exchange, and review the statistics.

   ```text
   Purview -> eDiscovery -> (Standard) -> Cases -> create case -> Searches -> New search
   Conditions: keywords / sensitive info type
   Locations: SharePoint + OneDrive + Exchange -> run -> review statistics
   ```

2. Note what eDiscovery adds beyond search: the ability to place a hold and export results for an investigation or legal request, under scoped eDiscovery roles.

   ```text
   eDiscovery case -> Holds (preserve content) ; Export (package results)
   Roles: eDiscovery Manager / Reviewer
   ```

3. Open SharePoint Advanced Management capabilities. Review the oversharing and governance reports it provides (requires the SharePoint Advanced Management license).

   ```text
   SharePoint admin center -> Reports / Data access governance
   (SharePoint Advanced Management adds oversharing reports, restricted access control, inactive site policies)
   ```

4. Run a Data Access Governance report to find the most exposed sites — those with 'Everyone except external users' links or the widest sharing.

   ```text
   SharePoint admin center -> Reports -> Data access governance
   Reports: 'Sharing links' (Anyone / People in org) ; 'Sensitivity labels' ; 'Permissioned users'
   Sort to find the worst-exposed sites
   ```

5. Pick the worst-exposed site and remediate it. Apply a control such as Restricted Access Control (limit the site to a defined group) or remove the broad links surfaced by the report.

   ```text
   SharePoint admin center -> Active sites -> (worst site) -> Settings
   Apply: Restricted Access Control policy (allow only a specified group)
   or remediate the broad links from the DAG report
   ```

6. Apply an inactive-site or site-lifecycle policy to reduce future exposure from abandoned sites that accumulate stale, over-permissioned content.

   ```text
   SharePoint admin center -> Policies -> Site lifecycle management / Inactive site policy -> configure
   ```

7. Re-run the Data Access Governance report (or note it will refresh) to confirm the remediated site is no longer among the worst-exposed, closing the loop.

   ```text
   SharePoint admin center -> Reports -> Data access governance -> confirm the remediated site's exposure has dropped
   ```

8. Record the oversharing programme in your Runbook: the eDiscovery search you can run, the DAG reports you use, the site you remediated and how, and the lifecycle policy you set.

   ```text
   Log: Lab 13 — eDiscovery content search run; DAG reports reviewed; worst site remediated with Restricted Access Control; inactive-site policy set. Tenant now Copilot-ready.
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when an eDiscovery content search returns results across workloads, a Data Access Governance report has surfaced your most over-permissioned sites, and you have remediated at least one of them with a restricted-access control or by removing broad links — completing the tenant's Copilot readiness.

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

- **Previous:** [Lab 12 — DSPM for AI, Compliance Manager and Data Explorer](../lab12-dspm-for-ai-compliance-manager-and/README.md)
- **Next:** [Lab 14 — Copilot vs Agents, Licensing Models and Assigning Licenses](../lab14-copilot-vs-agents-licensing-models-and/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
