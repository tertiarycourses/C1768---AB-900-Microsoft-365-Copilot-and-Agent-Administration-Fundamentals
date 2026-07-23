# Lab 7 — Create and Publish Sensitivity Labels

**Course:** AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) · **Topic 02:** Microsoft Purview — Information Protection and Data Loss Prevention

## Objective

Build a sensitivity label scheme that classifies and protects content, and publish it so it reaches users and Copilot honours it.

## Context

Sensitivity labels are the core of information protection and the control Copilot most directly respects: a label can encrypt a file and restrict its usage rights, and Copilot honours those rights when it decides what it may summarise or generate. In this lab you design a small, clear label taxonomy, configure protection on the most sensitive label, publish the labels to your pilot users through a label policy, and apply a label to prove the protection travels with the file. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

## What You'll Build

A published set of sensitivity labels (including one that encrypts and restricts access), a label policy scoped to the pilot group, and a labelled, protected test document.

**Tools used:** Microsoft Purview Information Protection, sensitivity labels, label policies, encryption and usage rights

## Before You Start

- You are signed in to your Microsoft 365 tenant with an administrator account.
- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.
- Your Copilot Administration Runbook from Lab 1 is open beside you.
- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.
- You use only a tenant and data you are authorised to administer. No real client personal or financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.

## Steps

1. Design a small taxonomy first — too many labels kill adoption. Write a three- or four-tier scheme in your Runbook before you build anything.

   ```text
   Taxonomy: Public | General | Confidential | Highly Confidential
   (Highly Confidential = client financial data, encrypted and access-restricted.)
   ```

2. Create the labels. In Purview Information Protection, create each label with a clear name and description, defining scope as items (files and emails).

   ```text
   Purview -> Information Protection -> Labels -> Create a label
   Name each label; scope = Items (Files & emails)
   ```

3. Add protection to the top label. On 'Highly Confidential', configure encryption and assign usage rights so only defined users/groups can open and use the content.

   ```text
   Highly Confidential -> Protection settings -> Encrypt
   Assign permissions: Copilot Pilot -> Co-Author (or Viewer)
   Optionally: content marking (watermark/header 'HIGHLY CONFIDENTIAL')
   ```

4. Add visual marking to a middle label so classification is visible without encryption. On 'Confidential', add a header or footer.

   ```text
   Confidential -> Content marking -> Footer: 'Confidential — Straits Advisory Group'
   ```

5. Publish the labels with a label policy scoped to your pilot group, and set sensible policy behaviour so labelling actually happens.

   ```text
   Purview -> Information Protection -> Label policies -> Publish labels
   Labels: the four above
   Users/groups: Copilot Pilot
   Policy settings: default label = General; require a justification to lower a label; (optionally) require a label on items
   ```

6. Apply a label as a user to prove it works. In Word/Excel online or desktop as a pilot user, apply 'Highly Confidential' to a test document and confirm the encryption/marking is applied.

   ```text
   Open a test document as a pilot user -> Sensitivity -> Highly Confidential
   Expected: marking appears; the file is now encrypted with the assigned rights
   ```

7. Test that protection travels with the file. As a user who is NOT granted rights on the label, try to open the labelled document and confirm access is denied.

8. Connect the label to Copilot in one line in your Runbook: because Copilot honours label rights, content a user cannot open under the label is content Copilot will not surface to them.

   ```text
   Note: Copilot respects sensitivity-label encryption and usage rights, so labels directly bound Copilot's output.
   ```

9. Record the label scheme in your Runbook: the taxonomy, which label encrypts and who it grants rights to, the policy scope, and the default/justification settings.

   ```text
   Log: Lab 7 — sensitivity labels published to pilot; Highly Confidential encrypts and restricts to Copilot Pilot; default label General; justification required to downgrade
   ```

## Verification

**Test it — you have finished this lab when:**

You have finished when your labels are published to the pilot group, a pilot user can apply 'Highly Confidential' to a document and see it encrypted, a user without rights is denied access to that document, and your Runbook explains how the label constrains what Copilot can surface.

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

- **Previous:** [Lab 6 — Tour Microsoft Purview and Classify Your Data](../lab06-tour-microsoft-purview-and-classify-your/README.md)
- **Next:** [Lab 8 — Data Loss Prevention Policies and Alerts](../lab08-data-loss-prevention-policies-and-alerts/README.md)

> Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.
