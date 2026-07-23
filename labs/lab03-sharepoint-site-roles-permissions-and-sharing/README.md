# Lab 3 — SharePoint Site Roles, Permissions and Sharing

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 01:** Microsoft 365 Core Services, Identity and Security

## Objective

Configure SharePoint site roles and permission levels, and set tenant and site sharing so you can reason about what Copilot could surface.

## Context

Copilot answers from content a user can already open, and in most organisations that content lives in SharePoint and OneDrive. So before you touch Copilot you must understand SharePoint's permission model: owners, members and visitors mapped to permission levels, and the sharing links that quietly widen access. In this lab you create a site, work its role groups, and set tenant- and site-level sharing to sensible defaults — the first, decisive step against the oversharing you will hunt down on Day 3. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A SharePoint team site with owners, members and visitors correctly assigned, tenant sharing set to a safe default, and a documented view of default sharing links.

**Tools used:** SharePoint admin center, SharePoint site permissions, sharing links, Microsoft 365 groups

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Create a team site to work with. In the SharePoint admin center open Sites, then Active sites, and create a site named 'Client Engagements' owned by a pilot user.

   ```text
   SharePoint admin center -> Sites -> Active sites -> Create -> Team site
   Name: Client Engagements   Owner: <pilot user>
   ```

2. Open the site's permissions and identify the three default role groups and the permission level each carries. This owner/member/visitor split is the model every SharePoint site uses.

   ```text
   Site -> Settings (gear) -> Site permissions
   Owners  -> Full Control
   Members -> Edit
   Visitors -> Read
   ```

3. Add users to the correct role, deliberately. Put a pilot user in Members (Edit) and another in Visitors (Read), and confirm you would never place ordinary users in Owners.

   ```text
   Site -> Site permissions -> Add members / Share site
   Member -> Edit;  Visitor -> Read
   ```

4. Inspect how sharing links widen access beyond these groups. Open a document, choose Share, and read the link types — 'Anyone', 'People in your organisation', and 'Specific people' — noting that 'Anyone' and org-wide links are the classic oversharing sources.

   ```text
   Document -> Share -> Link settings
   Anyone with the link        -> anonymous, highest risk
   People in <org> with the link -> everyone internal can open
   Specific people             -> least privilege
   ```

5. Set safe tenant-level sharing defaults. In the SharePoint admin center set the external sharing level and change the default sharing link to the least-permissive option, so new links do not silently grant broad access.

   ```text
   SharePoint admin center -> Policies -> Sharing
   External sharing: set to 'New and existing guests' or tighter for the course
   Default link type: 'Specific people'
   Default link permission: 'View'
   ```

6. Set site-level sharing on the Client Engagements site to match or tighten the tenant default, showing that a sensitive site can be more restrictive than the tenant.

   ```text
   SharePoint admin center -> Sites -> Active sites -> Client Engagements -> Sharing
   Set to 'Only people in your organization' or tighter
   ```

7. Check the effect from a user's seat. As the Read-only visitor, confirm you can open but not edit, and as a non-member confirm you cannot reach the site at all unless a link was shared.

8. Record the permission and sharing decisions in your Runbook — the site's role assignments, the tenant default link type, and the sites you have marked as sensitive for later oversharing review.

   ```text
   Log: Lab 3 — SharePoint roles set (owner/member/visitor); tenant default link = Specific people/View; Client Engagements marked sensitive for Day 3 oversharing review
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when the Client Engagements site has owners, members and visitors assigned to the right permission levels, the tenant default sharing link is 'Specific people', and you can explain how an 'Anyone' or org-wide link would let Copilot surface a file to someone who was never meant to see it.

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

- **Previous:** [Lab 2 — Licensing and Feature Accessibility](../lab02-licensing-and-feature-accessibility/README.md)
- **Next:** [Lab 4 — Harden Identity — Entra ID, MFA and Conditional Access](../lab04-harden-identity-entra-id-mfa-and/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
