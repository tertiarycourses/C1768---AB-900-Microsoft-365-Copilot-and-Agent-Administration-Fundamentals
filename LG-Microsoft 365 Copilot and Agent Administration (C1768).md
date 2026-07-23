# AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals — Learner Guide

**Course Code:** C1768  |  **Conducted by:** Tertiary Infotech Academy Pte Ltd (UEN 201200696W)  |  **Version v1.0 · 23 July 2026**

## Contents

- [Introduction](#introduction)
- [Course Learning Outcomes](#course-learning-outcomes)
- [Before You Start — Preparation](#before-you-start--preparation)
- [Topic 01 — Microsoft 365 Core Services, Identity and Security  (Domain 1 · 30–35%)](#topic-01--microsoft-365-core-services-identity-and-security--domain-1--3035)
  - [Lab 1 — Provision Your Microsoft 365 Tenant and Map the Admin Centers](#lab-1--provision-your-microsoft-365-tenant-and-map-the-admin-centers)
  - [Lab 2 — Licensing and Feature Accessibility](#lab-2--licensing-and-feature-accessibility)
  - [Lab 3 — SharePoint Site Roles, Permissions and Sharing](#lab-3--sharepoint-site-roles-permissions-and-sharing)
  - [Lab 4 — Harden Identity — Entra ID, MFA and Conditional Access](#lab-4--harden-identity--entra-id-mfa-and-conditional-access)
  - [Lab 5 — Defender XDR, Secure Score, Audit Logs, PIM and App Registrations](#lab-5--defender-xdr-secure-score-audit-logs-pim-and-app-registrations)
- [Topic 02 — Microsoft Purview — Information Protection and Data Loss Prevention  (Domain 2 · 35–40%)](#topic-02--microsoft-purview--information-protection-and-data-loss-prevention--domain-2--3540)
  - [Lab 6 — Tour Microsoft Purview and Classify Your Data](#lab-6--tour-microsoft-purview-and-classify-your-data)
  - [Lab 7 — Create and Publish Sensitivity Labels](#lab-7--create-and-publish-sensitivity-labels)
  - [Lab 8 — Data Loss Prevention Policies and Alerts](#lab-8--data-loss-prevention-policies-and-alerts)
  - [Lab 9 — Insider Risk Management and Communication Compliance](#lab-9--insider-risk-management-and-communication-compliance)
- [Topic 03 — Data Governance, Copilot Data Access and Oversharing Control  (Domain 2 · 35–40%)](#topic-03--data-governance-copilot-data-access-and-oversharing-control--domain-2--3540)
  - [Lab 10 — Retention Policies and Data Lifecycle Management](#lab-10--retention-policies-and-data-lifecycle-management)
  - [Lab 11 — How Copilot Accesses Data — Graph, Permissions and the Oversharing Risk](#lab-11--how-copilot-accesses-data--graph-permissions-and-the-oversharing-risk)
  - [Lab 12 — DSPM for AI, Compliance Manager and Data Explorer](#lab-12--dspm-for-ai-compliance-manager-and-data-explorer)
  - [Lab 13 — eDiscovery, SharePoint Advanced Management and Data Access Governance](#lab-13--ediscovery-sharepoint-advanced-management-and-data-access-governance)
- [Topic 04 — Microsoft 365 Copilot and Agent Administration  (Domain 3 · 25–30%)](#topic-04--microsoft-365-copilot-and-agent-administration--domain-3--2530)
  - [Lab 14 — Copilot vs Agents, Licensing Models and Assigning Licenses](#lab-14--copilot-vs-agents-licensing-models-and-assigning-licenses)
  - [Lab 15 — Configure Copilot Features and Manage Billing Policies](#lab-15--configure-copilot-features-and-manage-billing-policies)
  - [Lab 16 — Copilot Analytics, Adoption and Prompt Management](#lab-16--copilot-analytics-adoption-and-prompt-management)
  - [Lab 17 — Create an Agent, Configure Access and Run It Through Approval](#lab-17--create-an-agent-configure-access-and-run-it-through-approval)
  - [Lab 18 — Monitor Agent Usage, Operational Insights and Lifecycle](#lab-18--monitor-agent-usage-operational-insights-and-lifecycle)
- [Wrap-Up](#wrap-up)
- [Next Steps](#next-steps)
- [Glossary](#glossary)


## Introduction

This Learner Guide accompanies the AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals (C1768) course. It carries the full detail of all 18 hands-on labs, in the order you will run them, together with the concepts each lab depends on.

The course is built around one running scenario — a firm making its Microsoft 365 tenant safe for Copilot — that you administer from the first lab to the last. Wherever possible use a Microsoft 365 sandbox tenant of your own; a worked reference scenario is supplied for anyone who cannot.


## Course Learning Outcomes

- LO1: Navigate the Microsoft 365, Exchange, SharePoint and Teams admin centers, and explain how core objects and license types govern feature access.
- LO2: Configure identity and access security with Microsoft Entra ID — authentication methods, MFA, Conditional Access and SSO — and troubleshoot sign-in problems.
- LO3: Apply Microsoft Defender XDR threat protection, interpret Identity Secure Score, and use audit logs, Privileged Identity Management and app registrations.
- LO4: Govern data for Microsoft 365 and Copilot with Microsoft Purview — sensitivity labels, DLP, retention, Insider Risk Management and Communication Compliance.
- LO5: Control how Copilot accesses data via Microsoft Graph, and manage oversharing with DSPM for AI, SharePoint Advanced Management, eDiscovery and data access governance.
- LO6: Administer Microsoft 365 Copilot and agents — licensing, feature configuration, adoption analytics, prompt management, agent creation, approval and lifecycle monitoring.


## Before You Start — Preparation

**What you need**

- A laptop (Windows or Mac) with a modern browser and a stable internet connection.
- A Microsoft 365 tenant you can administer — ideally a free Microsoft 365 E5 trial or a Microsoft 365 Developer Program sandbox with sample data.
- A Global Administrator (or equivalently privileged) account in that tenant, used only for this course.
- Microsoft 365 E5 or the equivalent trials, so Entra ID P2, Defender XDR and the premium Purview solutions are available to explore.
- A Microsoft 365 Copilot trial or licence if available; where it is not, the Copilot and agent labs are completed as guided configuration-and-document walkthroughs in the admin center and the Copilot Studio trial.
- Optional but recommended: the Microsoft Graph PowerShell SDK, for the verification steps.

**Verify your setup**

Confirm you can sign in to the Microsoft 365 admin center as an administrator and, optionally, connect with Microsoft Graph PowerShell before Day 1 — every lab configures this same tenant.

```bash
Install-Module Microsoft.Graph -Scope CurrentUser
Connect-MgGraph -Scopes "User.Read.All","Directory.Read.All"
Get-MgOrganization | Format-List DisplayName, Id
```

**Conventions used in every lab**

- Placeholders such as <YOUR_TENANT>, <YOUR_ADMIN_UPN> and <PILOT_GROUP> are replaced with your own values.
- Every lab ends with a 'Test it' step — an explicit check in the portal or in PowerShell before you move on.
- Each lab adds a dated entry to your Copilot Administration Runbook, so you finish with a complete configuration record.


## Topic 01 — Microsoft 365 Core Services, Identity and Security  (Domain 1 · 30–35%)

Admin centers and core objects · Licensing and feature access · SharePoint roles · Zero Trust, Entra ID, MFA and Conditional Access · Defender XDR, Secure Score, audit logs, PIM and app registrations

**Key concepts**

- ('Microsoft 365 admin centers', 'The Microsoft 365, Exchange, SharePoint, Teams and Entra admin centers each own a slice of the tenant; knowing which center owns an object is half of administration.')
- ('Core objects', 'Users, groups, licenses, mailboxes, sites and teams are the objects every policy targets — and what Copilot governance ultimately rides on.')
- ('License types and feature access', 'A feature only appears if the assigned license includes it; Copilot, Entra ID P2 and premium Purview features each depend on the right base and add-on licenses.')
- ('SharePoint roles and permissions', 'Site owners, members and visitors map to permission levels; sharing links and access requests decide who can reach content — and what Copilot can surface.')
- ('Zero Trust', 'Verify explicitly, use least-privilege access, assume breach — the three principles that shape every identity and access decision in Microsoft 365.')
- ('Authentication vs authorization', 'Authentication proves who you are; authorization decides what you may do. Copilot honours both and never returns content a user is not authorized to open.')
- ('Microsoft Entra ID', 'The identity backbone: users, groups, roles and the authentication methods that protect every sign-in to Microsoft 365.')
- ('Multifactor authentication', 'A second factor blocks the large majority of identity attacks; authentication methods and registration policy decide how MFA is enforced.')
- ('Conditional Access', 'Policies that grant, block or challenge access based on user, device, location and risk — the primary control plane for Zero Trust.')
- ('Single sign-on', 'One authenticated identity reaching many applications, reducing password sprawl while centralising control and monitoring.')
- ('Troubleshooting sign-ins', 'Sign-in logs, MFA registration state, the Conditional Access what-if tool and risky sign-in signals tell you why an access attempt failed.')
- ('Microsoft Defender XDR', 'Correlated threat protection across identity, endpoints, email and cloud apps, investigated from one portal.')
- ('Identity Secure Score', 'A measured percentage of recommended identity protections in place, with prioritised actions to raise it.')
- ('Audit logs and Privileged Identity Management', 'The unified audit log records who did what; PIM makes admin roles just-in-time and approval-gated instead of standing.')
- ('App registrations and enterprise applications', 'How third-party and custom apps — and agents — are granted delegated or application permissions to tenant data.')


### Lab 1 — Provision Your Microsoft 365 Tenant and Map the Admin Centers

Learning outcome: Establish an administrable Microsoft 365 tenant, tour the core admin centers, and map the objects and services each one owns..

Goal: This is the foundation lab, and the tenant you set up here is the one you harden for the next four days. First you get a real Microsoft 365 tenant you can administer — a free E5 trial or a Developer Program sandbox — and confirm you hold an administrator role. Then you tour the five admin centers you will live in (Microsoft 365, Exchange, SharePoint, Teams and Entra) and learn which objects each one owns, because knowing where a setting lives is half of administration. Finally you start your Copilot Administration Runbook, the record every later lab writes into. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A signed-in, administrable Microsoft 365 tenant; a one-page map of the five admin centers and the objects each owns; and a started Copilot Administration Runbook.   (Tools: Microsoft 365 admin center, Exchange admin center, SharePoint admin center, Teams admin center, Microsoft Entra admin center, Microsoft Graph PowerShell.)

**Step-by-step**

1. Get an administrable Microsoft 365 tenant. Preferred: your own. Fallback: sign up for a free Microsoft 365 E5 trial, or join the Microsoft 365 Developer Program for a sandbox pre-loaded with sample users and data. Sign in at the admin center with your administrator account.

   ```bash
   Microsoft 365 admin center: https://admin.microsoft.com
   Microsoft 365 Developer Program: https://developer.microsoft.com/microsoft-365/dev-program
   Use an account dedicated to this course — never a shared production admin login.
   ```

2. Confirm your account actually holds administrative rights. In the Microsoft 365 admin center open Users, then Active users, select your account and read its assigned roles. You need Global Administrator (or the more scoped roles the labs call out) to complete the course.

   ```bash
   Microsoft 365 admin center -> Users -> Active users -> (your account) -> Roles
   Expected: Global Administrator, or the equivalent scoped admin roles
   ```

3. Open each admin center once from the app launcher or the left-hand 'Show all' menu, and note the direct URL of each. These five portals are where every setting in this course lives.

   ```bash
   Microsoft 365 admin center : https://admin.microsoft.com
   Exchange admin center    : https://admin.exchange.microsoft.com
   SharePoint admin center  : https://<tenant>-admin.sharepoint.com
   Teams admin center       : https://admin.teams.microsoft.com
   Microsoft Entra admin center : https://entra.microsoft.com
   ```

4. Build a one-line 'who owns what' map in your Runbook. For each admin center, write the primary objects it owns, so that later you always know where to go.

   ```bash
   Microsoft 365 admin center : users, groups, licenses, tenant-wide settings, service health
   Exchange admin center    : mailboxes, mail flow, transport rules
   SharePoint admin center  : sites, sharing controls, Data Access Governance
   Teams admin center       : teams, meeting and messaging policies
   Entra admin center       : identities, roles, authentication, Conditional Access
   ```

5. Look at the core objects themselves. In the Microsoft 365 admin center, open Users and then Teams & groups, and note how a user, a group, a license and a group-owned site/team are distinct objects that policies later target.

   ```bash
   Microsoft 365 admin center -> Users -> Active users
   Microsoft 365 admin center -> Teams & groups -> Active teams & groups
   ```

6. Create a pilot group you will reuse all course. Make a security group named 'Copilot Pilot' and add two or three test users to it. Later labs assign licenses, Conditional Access and Copilot to this group rather than to individuals.

   ```bash
   Microsoft 365 admin center -> Teams & groups -> Active teams & groups -> Add a group
   Type: Security
   Name: Copilot Pilot
   Members: 2-3 test users
   ```

7. Optional but recommended: connect with Microsoft Graph PowerShell and read the tenant back, so you have a scriptable way to verify settings in later labs.

   ```bash
   Install-Module Microsoft.Graph -Scope CurrentUser
   Connect-MgGraph -Scopes "User.Read.All","Group.Read.All","Organization.Read.All"
   Get-MgOrganization | Format-List DisplayName, Id
   Get-MgGroup -Filter "displayName eq 'Copilot Pilot'" | Format-List DisplayName, Id
   ```

8. Start your Copilot Administration Runbook as a document you keep open for the whole course. Record the tenant name and ID, your admin account, the admin-center map, and the Copilot Pilot group. Every lab from here adds a dated entry.

   ```bash
   COPILOT ADMINISTRATION RUNBOOK
   Tenant: <tenant name>   Tenant ID: <guid>
   Admin account: <YOUR_ADMIN_UPN>
   Admin centers: (the map from the step above)
   Pilot group: Copilot Pilot (<group id>)
   Log: Lab 1 — tenant provisioned and admin centers mapped
   ```


**Test it**

You have finished when you can sign in to all five admin centers, your account shows an administrator role, the 'Copilot Pilot' security group exists with members, and your Runbook records the tenant details and the admin-center-to-object map.

> **Note:** Full commands and screenshots are in labs/lab-01-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 2 — Licensing and Feature Accessibility

Learning outcome: Explain how license types govern which features appear, and assign and verify the licenses this course depends on..

Goal: A Microsoft 365 feature only exists for a user if their assigned license includes it — and this is the single most common reason an admin cannot find a setting a colleague can. In this lab you inventory the licenses in your tenant, see how a base license (such as Microsoft 365 E5) unlocks Entra ID P2, Defender and premium Purview, and how Microsoft 365 Copilot is a separate add-on on top of that. You then assign licenses to your pilot group and prove that feature access follows the license. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A license inventory for your tenant, licenses assigned to the pilot group by group-based licensing, and a documented map of which capability each license unlocks.   (Tools: Microsoft 365 admin center (Billing, Licenses), group-based licensing, Microsoft Graph PowerShell.)

**Step-by-step**

1. Inventory what you have. In the Microsoft 365 admin center open Billing, then Licenses, and list each subscription, how many seats it has and how many are assigned. This is the menu of features your tenant can actually grant.

   ```bash
   Microsoft 365 admin center -> Billing -> Licenses
   ```

2. Map licenses to capabilities in your Runbook so you never hunt for a missing feature again. Record which base and add-on licenses unlock the tools this course uses.

   ```bash
   Microsoft 365 E3/E5     : core Office, SharePoint, Teams, Exchange
   Entra ID P1/P2          : Conditional Access (P1), PIM & risky sign-ins (P2)
   Microsoft 365 E5 / add-ons : Defender XDR, premium Purview (Insider Risk, Comms Compliance, DSPM for AI)
   Microsoft 365 Copilot   : separate per-user add-on, required for Copilot in the apps
   SharePoint Advanced Management : oversharing reports and controls
   ```

3. Open one subscription and expand its service plans to see that a 'license' is really a bundle of individual services you can switch on or off per user.

   ```bash
   Microsoft 365 admin center -> Billing -> Licenses -> (a subscription) -> ...or per user under Active users -> Licenses and apps
   ```

4. Assign licenses to the pilot group with group-based licensing, so membership drives entitlement instead of manual per-user assignment. Assign your base license to the Copilot Pilot group.

   ```bash
   Microsoft 365 admin center -> Teams & groups -> Active teams & groups -> Copilot Pilot -> ... 
   (or Entra admin center -> Groups -> Copilot Pilot -> Licenses -> Assignments)
   Assign: Microsoft 365 E5 (or your base license)
   ```

5. Prove feature access follows the license. Sign in as a pilot user (or view their account) and confirm the licensed apps and services now appear; then look at an unlicensed test user and confirm the same feature is absent.

   ```bash
   Microsoft 365 admin center -> Users -> Active users -> (pilot user) -> Licenses and apps
   Compare with an unlicensed user: the licensed services are missing
   ```

6. Locate where Microsoft 365 Copilot licenses live, so you know the assignment surface before Day 4. If you have Copilot licenses, note the seat count; if not, note that the Copilot labs will be configuration-and-document walkthroughs.

   ```bash
   Microsoft 365 admin center -> Billing -> Licenses -> Microsoft 365 Copilot
   or Copilot admin surface: Microsoft 365 admin center -> Copilot
   ```

7. Verify license assignment in PowerShell so you have an auditable check. List the licenses (SKUs) in the tenant and confirm a pilot user is assigned.

   ```bash
   Get-MgSubscribedSku | Select-Object SkuPartNumber, ConsumedUnits, @{n='Enabled';e={$_.PrepaidUnits.Enabled}}
   Get-MgUserLicenseDetail -UserId <pilot-user-UPN> | Select-Object SkuPartNumber
   ```

8. Record the outcome in your Runbook: the subscriptions held, what each unlocks, that the pilot group is licensed by group-based licensing, and whether Copilot licenses are available in your tenant.

   ```bash
   Log: Lab 2 — license inventory captured; pilot group licensed via group-based licensing; Copilot add-on availability = <yes/no>
   ```


**Test it**

You have finished when the Copilot Pilot group has a base license assigned by group-based licensing, a pilot user shows the licensed services while an unlicensed user does not, and your Runbook maps each license to the capabilities it unlocks.

> **Note:** Full commands and screenshots are in labs/lab-02-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 3 — SharePoint Site Roles, Permissions and Sharing

Learning outcome: Configure SharePoint site roles and permission levels, and set tenant and site sharing so you can reason about what Copilot could surface..

Goal: Copilot answers from content a user can already open, and in most organisations that content lives in SharePoint and OneDrive. So before you touch Copilot you must understand SharePoint's permission model: owners, members and visitors mapped to permission levels, and the sharing links that quietly widen access. In this lab you create a site, work its role groups, and set tenant- and site-level sharing to sensible defaults — the first, decisive step against the oversharing you will hunt down on Day 3. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A SharePoint team site with owners, members and visitors correctly assigned, tenant sharing set to a safe default, and a documented view of default sharing links.   (Tools: SharePoint admin center, SharePoint site permissions, sharing links, Microsoft 365 groups.)

**Step-by-step**

1. Create a team site to work with. In the SharePoint admin center open Sites, then Active sites, and create a site named 'Client Engagements' owned by a pilot user.

   ```bash
   SharePoint admin center -> Sites -> Active sites -> Create -> Team site
   Name: Client Engagements   Owner: <pilot user>
   ```

2. Open the site's permissions and identify the three default role groups and the permission level each carries. This owner/member/visitor split is the model every SharePoint site uses.

   ```bash
   Site -> Settings (gear) -> Site permissions
   Owners  -> Full Control
   Members -> Edit
   Visitors -> Read
   ```

3. Add users to the correct role, deliberately. Put a pilot user in Members (Edit) and another in Visitors (Read), and confirm you would never place ordinary users in Owners.

   ```bash
   Site -> Site permissions -> Add members / Share site
   Member -> Edit;  Visitor -> Read
   ```

4. Inspect how sharing links widen access beyond these groups. Open a document, choose Share, and read the link types — 'Anyone', 'People in your organisation', and 'Specific people' — noting that 'Anyone' and org-wide links are the classic oversharing sources.

   ```bash
   Document -> Share -> Link settings
   Anyone with the link        -> anonymous, highest risk
   People in <org> with the link -> everyone internal can open
   Specific people             -> least privilege
   ```

5. Set safe tenant-level sharing defaults. In the SharePoint admin center set the external sharing level and change the default sharing link to the least-permissive option, so new links do not silently grant broad access.

   ```bash
   SharePoint admin center -> Policies -> Sharing
   External sharing: set to 'New and existing guests' or tighter for the course
   Default link type: 'Specific people'
   Default link permission: 'View'
   ```

6. Set site-level sharing on the Client Engagements site to match or tighten the tenant default, showing that a sensitive site can be more restrictive than the tenant.

   ```bash
   SharePoint admin center -> Sites -> Active sites -> Client Engagements -> Sharing
   Set to 'Only people in your organization' or tighter
   ```

7. Check the effect from a user's seat. As the Read-only visitor, confirm you can open but not edit, and as a non-member confirm you cannot reach the site at all unless a link was shared.
8. Record the permission and sharing decisions in your Runbook — the site's role assignments, the tenant default link type, and the sites you have marked as sensitive for later oversharing review.

   ```bash
   Log: Lab 3 — SharePoint roles set (owner/member/visitor); tenant default link = Specific people/View; Client Engagements marked sensitive for Day 3 oversharing review
   ```


**Test it**

You have finished when the Client Engagements site has owners, members and visitors assigned to the right permission levels, the tenant default sharing link is 'Specific people', and you can explain how an 'Anyone' or org-wide link would let Copilot surface a file to someone who was never meant to see it.

> **Note:** Full commands and screenshots are in labs/lab-03-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 4 — Harden Identity — Entra ID, MFA and Conditional Access

Learning outcome: Apply Zero Trust to sign-in by enforcing MFA through a Conditional Access policy and troubleshooting a blocked sign-in..

Goal: Copilot inherits your identity posture, so a weak sign-in is a weak Copilot. In this lab you put the Zero Trust principle 'verify explicitly' into practice: you review Entra authentication methods, then build a Conditional Access policy that requires multifactor authentication for your pilot users. You start it in report-only mode — the professional way to test a policy without locking anyone out — then enforce it, and finally read the sign-in logs to troubleshoot exactly why an access attempt was challenged or blocked. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A Conditional Access policy that enforces MFA for the pilot group, validated first in report-only mode, plus a documented sign-in-log troubleshooting walk-through.   (Tools: Microsoft Entra admin center, authentication methods, Conditional Access, sign-in logs, MFA.)

**Step-by-step**

1. Review the authentication methods available to your users. In the Entra admin center open the authentication methods policy and note which methods (Microsoft Authenticator, FIDO2, SMS) are enabled and for whom.

   ```bash
   Entra admin center -> Protection -> Authentication methods -> Policies
   ```

2. State the Zero Trust intent for this policy in one line in your Runbook before you build anything: which users, which apps, what condition, what control. A policy you cannot state, you cannot troubleshoot.

   ```bash
   Intent: For Copilot Pilot users, on all cloud apps, require multifactor authentication on every sign-in.
   ```

3. Create a Conditional Access policy targeting the pilot group. Assign users = Copilot Pilot, target resources = all cloud apps, and set the grant control to Require multifactor authentication.

   ```bash
   Entra admin center -> Protection -> Conditional Access -> Policies -> New policy
   Name: CA01 - Require MFA for Copilot Pilot
   Users: Copilot Pilot
   Target resources: All cloud apps
   Grant: Require multifactor authentication
   ```

4. Turn the policy on in Report-only mode first, not On. Report-only evaluates the policy on real sign-ins and records what WOULD have happened, so you can confirm it before enforcing.

   ```bash
   Enable policy: Report-only
   Save
   ```

5. Generate sign-ins and inspect the report-only result. Sign in as a pilot user, then open the sign-in logs and read the Report-only tab of that sign-in to confirm the MFA policy would apply.

   ```bash
   Entra admin center -> Monitoring & health -> Sign-in logs -> (the sign-in) -> Report-only tab
   Expected: CA01 shows 'Report-only: would apply' with grant = MFA required
   ```

6. Enforce the policy. Set CA01 to On, then sign in again as a pilot user and complete the MFA prompt, proving the control now actually challenges the sign-in.

   ```bash
   Conditional Access -> CA01 -> Enable policy: On -> Save
   Then sign in as a pilot user: expect an MFA prompt
   ```

7. Troubleshoot a blocked or challenged sign-in from the logs — the core Domain 1 skill. Open a sign-in event and read the Conditional Access tab to see exactly which policy applied and why, and the Basic info tab for the failure reason.

   ```bash
   Entra admin center -> Sign-in logs -> (a failed/challenged sign-in)
   Conditional Access tab: which policies applied and the grant result
   Basic info tab: sign-in error code and failure reason (e.g. MFA required, MFA incomplete)
   ```

8. Use the Conditional Access what-if tool to predict policy impact without a real sign-in — the safe way to answer 'what will happen to this user on this app?'.

   ```bash
   Entra admin center -> Conditional Access -> What If
   Select a user, an app and conditions -> Run -> read which policies would apply
   ```

9. Record the identity hardening in your Runbook: the policy name and scope, that it was validated in report-only before enforcement, and the troubleshooting path you used to read a sign-in.

   ```bash
   Log: Lab 4 — CA01 requires MFA for Copilot Pilot; validated in report-only then enforced; sign-in troubleshooting via Sign-in logs -> Conditional Access tab
   ```


**Test it**

You have finished when a pilot user is challenged for MFA by policy CA01, you validated the policy in report-only before enforcing it, and you can open a sign-in log entry and state which Conditional Access policy applied and why the sign-in was challenged or blocked.

> **Note:** Full commands and screenshots are in labs/lab-04-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 5 — Defender XDR, Secure Score, Audit Logs, PIM and App Registrations

Learning outcome: Read the tenant's threat-protection and identity posture, make admin roles just-in-time with PIM, and inspect how apps and agents are granted permissions..

Goal: This lab rounds out Domain 1 by touching the tools you use to watch and tighten the tenant. You open Microsoft Defender XDR to see threat protection correlated in one portal, read the Identity Secure Score and action one recommendation to raise it, and search the unified audit log so you can answer 'who did what'. Then you apply least privilege to administration itself with Privileged Identity Management, and finally inspect app registrations and enterprise applications — the exact mechanism by which agents will later be granted access to tenant data. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

An improved Identity Secure Score action, an audit-log search result, an admin role made eligible-not-permanent in PIM, and a documented review of an app's granted permissions.   (Tools: Microsoft Defender portal, Identity Secure Score, Microsoft Purview Audit, Entra PIM, app registrations, enterprise applications.)

**Step-by-step**

1. Open the Microsoft Defender portal and get oriented. Look at the Incidents & alerts and the coverage across identity, endpoints, email and cloud apps — this is the single pane for Defender XDR.

   ```bash
   Microsoft Defender portal: https://security.microsoft.com
   -> Incidents & alerts -> Incidents
   ```

2. Open the Identity Secure Score and read your current percentage and the top recommended actions. This score measures how many recommended identity protections are actually in place.

   ```bash
   Microsoft Entra admin center -> Identity Secure Score
   (or Defender portal -> Secure Score for the broader Microsoft Secure Score)
   ```

3. Action one recommendation to raise the score — for example confirming that MFA is required for admins (which your Lab 4 policy supports) or that legacy authentication is blocked. Note the score change.

   ```bash
   Identity Secure Score -> (an improvement action) -> follow the remediation -> mark/observe status
   Example: 'Require MFA for administrative roles' or 'Block legacy authentication'
   ```

4. Search the unified audit log so you can answer accountability questions. In Microsoft Purview open Audit and run a search over the last 24 hours for admin activity, then open one record.

   ```bash
   Microsoft Purview portal: https://purview.microsoft.com -> Audit
   Date range: last 24 hours
   Activities: e.g. 'Added member to group' / 'Assigned license'
   Run search -> open a record to see who, what, when
   ```

5. Apply least privilege to administration with Privileged Identity Management. Make an admin role eligible rather than permanently active, so it must be activated just-in-time with justification.

   ```bash
   Entra admin center -> Identity governance -> Privileged Identity Management -> Microsoft Entra roles -> Roles
   Select a role (e.g. a scoped admin) -> Add assignments -> Assignment type: Eligible
   (Requires Entra ID P2)
   ```

6. Experience just-in-time elevation. As the assigned user, activate the eligible role for a limited time with a justification, and confirm the activation is recorded.

   ```bash
   Entra admin center -> PIM -> My roles -> Eligible assignments -> Activate
   Set duration and justification -> Activate
   ```

7. Inspect how applications are granted access — the foundation for how agents reach data. Open App registrations and Enterprise applications in Entra and read one app's API permissions, distinguishing delegated (as the user) from application (as itself) permissions.

   ```bash
   Entra admin center -> Applications -> App registrations -> (an app) -> API permissions
   Entra admin center -> Applications -> Enterprise applications -> (an app) -> Permissions
   Delegated = acts as the signed-in user; Application = acts as itself, tenant-wide
   ```

8. Review who can consent to apps, since over-broad consent is how a rogue app or agent gains data access. Check the user consent settings and note whether admin consent is required.

   ```bash
   Entra admin center -> Enterprise applications -> Consent and permissions -> User consent settings
   Recommended: users can consent only to low-risk, verified-publisher permissions; else require admin consent
   ```

9. Record the posture in your Runbook: your Secure Score and the action you took, the audit search you can now run, the role you made eligible in PIM, and the app-consent stance for the tenant.

   ```bash
   Log: Lab 5 — Secure Score baseline + 1 action; audit search validated; admin role set Eligible in PIM; user app-consent restricted to verified publishers
   ```


**Test it**

You have finished when you have raised or confirmed one Identity Secure Score action, returned an admin activity from an audit-log search, made an admin role Eligible in PIM and activated it just-in-time, and can explain the difference between delegated and application permissions for an app or agent.

> **Note:** Full commands and screenshots are in labs/lab-05-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


## Topic 02 — Microsoft Purview — Information Protection and Data Loss Prevention  (Domain 2 · 35–40%)

Purview capabilities · Sensitivity labels and classification · Data Loss Prevention · Insider Risk Management · Communication Compliance · Alerts and least-privilege investigation

**Key concepts**

- ('Microsoft Purview', 'The unified data governance and compliance suite: Information Protection, DLP, Insider Risk Management, Communication Compliance, Data Lifecycle Management and DSPM for AI.')
- ('Data classification', 'Sensitive information types, trainable classifiers and exact data match identify what data you hold before you can protect it.')
- ('Sensitivity labels', 'Labels that classify and protect content — encryption, watermarks and usage rights — and travel with the file wherever it goes.')
- ('Label policies', 'Publishing, default labels, mandatory labelling and auto-labelling decide how labels reach users and content at scale.')
- ('Why labels matter for Copilot', 'Copilot honours sensitivity labels: label-enforced encryption and usage rights flow into what Copilot may summarise or generate.')
- ('Data Loss Prevention', 'Policies that detect and stop sensitive data leaving through email, Teams, endpoints and the cloud.')
- ('DLP policy design', 'Locations, conditions, actions and user overrides — start in test or notify mode before you enforce.')
- ('DLP alerts', 'Where matches surface, how to triage them from the alert dashboard, and how to tune false positives.')
- ('Insider Risk Management', 'Policies that detect risky user activity — data theft before departure, leaks and policy violations — using pseudonymised signals.')
- ('Communication Compliance', 'Detecting inappropriate or non-compliant messages across Teams, Outlook and other channels.')
- ('Compliance boundaries and least privilege', 'Purview role groups scope who can see what; an investigator sees only what their role permits.')
- ('Monitoring and alerts', 'Every Purview solution raises alerts — a governed tenant reviews and acts on them rather than collecting them.')


### Lab 6 — Tour Microsoft Purview and Classify Your Data

Learning outcome: Navigate the Microsoft Purview solutions and use data classification to discover what sensitive data the tenant holds..

Goal: You cannot protect data you have not identified, so information protection starts with classification. In this lab you get oriented in the Microsoft Purview portal — the home of Information Protection, DLP, Insider Risk, Communication Compliance, Data Lifecycle Management and DSPM for AI — then use the built-in sensitive information types and trainable classifiers to see what confidential content already lives in your tenant. This inventory is the evidence base for the labels and DLP policies you build next. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

An orientation map of the Purview solutions, a run of Content Explorer showing classified content, and a shortlist of the sensitive information types that matter to your organisation.   (Tools: Microsoft Purview portal, data classification, sensitive information types, trainable classifiers, Content Explorer.)

**Step-by-step**

1. Open the Microsoft Purview portal and list the solutions available to you. Confirm you can see Information Protection, Data Loss Prevention, Data Lifecycle Management, Insider Risk Management, Communication Compliance and DSPM for AI (availability depends on your licensing).

   ```bash
   Microsoft Purview portal: https://purview.microsoft.com
   -> Solutions (left navigation)
   ```

2. Turn on auditing if it is not already on, because most Purview solutions depend on it. Confirm the unified audit log is recording.

   ```bash
   Microsoft Purview portal -> Audit -> confirm 'Auditing is on' (enable if prompted)
   ```

3. Explore the built-in sensitive information types (SITs) — the patterns Purview uses to recognise things like credit-card, NRIC/FIN and passport numbers. Find two or three relevant to your scenario.

   ```bash
   Purview -> Information Protection -> Classifiers -> Sensitive info types
   Examples for the scenario: 'Credit Card Number', 'Singapore NRIC', financial account patterns
   ```

4. Look at trainable classifiers, which recognise categories of content by example rather than by pattern (contracts, financial statements, source code). Note which built-in classifiers you could use.

   ```bash
   Purview -> Information Protection -> Classifiers -> Trainable classifiers
   ```

5. Run Content Explorer to see where classified content already sits across SharePoint, OneDrive and Exchange. Filter by a sensitive information type and open the list of matching locations.

   ```bash
   Purview -> Information Protection -> Explorers -> Content explorer
   Filter by a sensitive info type -> review matching files and locations
   (Access requires the Content Explorer role groups.)
   ```

6. Draw up your organisation's shortlist of sensitive data. In your Runbook, list the three or four data types that most need protection and label enforcement in your tenant.

   ```bash
   Sensitive data shortlist (scenario): client financial statements, engagement contracts, personal data (NRIC), pricing/rate cards
   ```

7. Confirm classification role access, since Content Explorer and the classifiers are gated by Purview role groups. Note who in the org would hold the Information Protection roles.

   ```bash
   Purview -> Settings/Roles & scopes -> Role groups
   Relevant: Information Protection, Content Explorer Content Viewer / List Viewer
   ```

8. Record the classification baseline in your Runbook: which solutions you can access, that auditing is on, the SITs and classifiers you will rely on, and your sensitive-data shortlist.

   ```bash
   Log: Lab 6 — Purview solutions mapped; auditing confirmed on; sensitive-data shortlist defined; Content Explorer reviewed
   ```


**Test it**

You have finished when auditing is confirmed on, you have run Content Explorer against at least one sensitive information type and seen matching locations, and your Runbook lists the sensitive data types your labels and DLP will target.

> **Note:** Full commands and screenshots are in labs/lab-06-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 7 — Create and Publish Sensitivity Labels

Learning outcome: Build a sensitivity label scheme that classifies and protects content, and publish it so it reaches users and Copilot honours it..

Goal: Sensitivity labels are the core of information protection and the control Copilot most directly respects: a label can encrypt a file and restrict its usage rights, and Copilot honours those rights when it decides what it may summarise or generate. In this lab you design a small, clear label taxonomy, configure protection on the most sensitive label, publish the labels to your pilot users through a label policy, and apply a label to prove the protection travels with the file. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A published set of sensitivity labels (including one that encrypts and restricts access), a label policy scoped to the pilot group, and a labelled, protected test document.   (Tools: Microsoft Purview Information Protection, sensitivity labels, label policies, encryption and usage rights.)

**Step-by-step**

1. Design a small taxonomy first — too many labels kill adoption. Write a three- or four-tier scheme in your Runbook before you build anything.

   ```bash
   Taxonomy: Public | General | Confidential | Highly Confidential
   (Highly Confidential = client financial data, encrypted and access-restricted.)
   ```

2. Create the labels. In Purview Information Protection, create each label with a clear name and description, defining scope as items (files and emails).

   ```bash
   Purview -> Information Protection -> Labels -> Create a label
   Name each label; scope = Items (Files & emails)
   ```

3. Add protection to the top label. On 'Highly Confidential', configure encryption and assign usage rights so only defined users/groups can open and use the content.

   ```bash
   Highly Confidential -> Protection settings -> Encrypt
   Assign permissions: Copilot Pilot -> Co-Author (or Viewer)
   Optionally: content marking (watermark/header 'HIGHLY CONFIDENTIAL')
   ```

4. Add visual marking to a middle label so classification is visible without encryption. On 'Confidential', add a header or footer.

   ```bash
   Confidential -> Content marking -> Footer: 'Confidential — Straits Advisory Group'
   ```

5. Publish the labels with a label policy scoped to your pilot group, and set sensible policy behaviour so labelling actually happens.

   ```bash
   Purview -> Information Protection -> Label policies -> Publish labels
   Labels: the four above
   Users/groups: Copilot Pilot
   Policy settings: default label = General; require a justification to lower a label; (optionally) require a label on items
   ```

6. Apply a label as a user to prove it works. In Word/Excel online or desktop as a pilot user, apply 'Highly Confidential' to a test document and confirm the encryption/marking is applied.

   ```bash
   Open a test document as a pilot user -> Sensitivity -> Highly Confidential
   Expected: marking appears; the file is now encrypted with the assigned rights
   ```

7. Test that protection travels with the file. As a user who is NOT granted rights on the label, try to open the labelled document and confirm access is denied.
8. Connect the label to Copilot in one line in your Runbook: because Copilot honours label rights, content a user cannot open under the label is content Copilot will not surface to them.

   ```bash
   Note: Copilot respects sensitivity-label encryption and usage rights, so labels directly bound Copilot's output.
   ```

9. Record the label scheme in your Runbook: the taxonomy, which label encrypts and who it grants rights to, the policy scope, and the default/justification settings.

   ```bash
   Log: Lab 7 — sensitivity labels published to pilot; Highly Confidential encrypts and restricts to Copilot Pilot; default label General; justification required to downgrade
   ```


**Test it**

You have finished when your labels are published to the pilot group, a pilot user can apply 'Highly Confidential' to a document and see it encrypted, a user without rights is denied access to that document, and your Runbook explains how the label constrains what Copilot can surface.

> **Note:** Full commands and screenshots are in labs/lab-07-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 8 — Data Loss Prevention Policies and Alerts

Learning outcome: Create a DLP policy that detects and stops sensitive data from leaving, validate it in test mode, then enforce it and triage its alerts..

Goal: Labels classify data; Data Loss Prevention keeps it from walking out the door. In this lab you build a DLP policy that watches for your organisation's sensitive information across Exchange, SharePoint, OneDrive and Teams, and blocks or warns when someone tries to share it externally. As with Conditional Access, you start in test mode with policy tips before you enforce, so you learn the impact without disrupting users. Then you trigger a match and triage it from the DLP alert dashboard. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A DLP policy protecting a sensitive information type, first run in simulation/test mode then enforced, plus a triaged DLP alert.   (Tools: Microsoft Purview Data Loss Prevention, DLP policy locations, conditions and actions, policy tips, DLP alerts.)

**Step-by-step**

1. State the DLP intent in one line before building — what data, which locations, what action — so the policy is testable.

   ```bash
   Intent: If content contains a Highly Confidential label OR a credit-card/NRIC number, block sharing it with people outside the organisation, and alert.
   ```

2. Create the DLP policy from a template or custom, and choose the locations to protect. Include Exchange, SharePoint, OneDrive and Teams for tenant-wide coverage.

   ```bash
   Purview -> Data Loss Prevention -> Policies -> Create policy
   Template: Custom (or a financial/privacy template)
   Locations: Exchange email, SharePoint sites, OneDrive accounts, Teams chat and channel messages
   ```

3. Define the rule conditions. Match on your sensitive information type and/or the 'Highly Confidential' sensitivity label, so the policy protects both pattern-detected and labelled content.

   ```bash
   Rule -> Conditions:
     Content contains: Sensitive info types -> (your SITs)
     OR Content contains: Sensitivity labels -> Highly Confidential
   ```

4. Set the actions and user experience. Restrict access / block sharing with people outside the organisation, show a policy tip, and allow an override with business justification where appropriate.

   ```bash
   Actions: Restrict access or block sharing to people outside your organization
   User notifications: on (policy tip)
   User overrides: allow with justification (optional) or block outright for the top tier
   Incident reports/alerts: on
   ```

5. Turn the policy on in test mode with policy tips, not enforced. This shows users the tip and logs matches without actually blocking, so you can measure impact.

   ```bash
   Policy mode: Test it out first (turn on policy tips)
   Save
   ```

6. Trigger a match. As a pilot user, try to share a document containing the sensitive data (or the Highly Confidential label) with an external address, and observe the policy tip in test mode.
7. Review the match in the DLP alerts dashboard and open the alert to see the matched content, the rule that fired, and the user action.

   ```bash
   Purview -> Data Loss Prevention -> Alerts -> open the alert
   Read: policy/rule matched, sensitive info detected, user, action taken
   ```

8. Enforce the policy once the test looks right. Switch the mode to On (enforce), then repeat the external-share attempt and confirm it is now blocked.

   ```bash
   Policy -> Edit -> Mode: On (enforce the policy) -> Save
   Retry external share: expect it to be blocked with the policy tip
   ```

9. Tune one false positive to practise reducing noise — for example narrowing a condition or raising the instance count so ordinary content stops matching.

   ```bash
   Rule -> Conditions -> adjust instance count / add exceptions -> Save
   ```

10. Record the DLP posture in your Runbook: the policy scope, the conditions, that it was validated in test mode before enforcement, and where its alerts are triaged.

   ```bash
   Log: Lab 8 — DLP policy blocks external sharing of Highly Confidential/SIT content across Exchange/SPO/OneDrive/Teams; tested then enforced; alerts triaged in Purview DLP Alerts
   ```


**Test it**

You have finished when your DLP policy shows a policy tip in test mode, an external share of protected content is blocked once enforced, and you have opened a DLP alert and read which rule fired, on what content and what action was taken.

> **Note:** Full commands and screenshots are in labs/lab-08-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 9 — Insider Risk Management and Communication Compliance

Learning outcome: Stand up an Insider Risk Management policy and a Communication Compliance policy, and review their alerts within least-privilege boundaries..

Goal: Some data risk comes not from outside attackers but from insiders — a departing employee taking client files, or inappropriate messages that create compliance exposure. In this lab you configure two Purview solutions that address this: Insider Risk Management, which uses pseudonymised signals to detect risky activity like data exfiltration, and Communication Compliance, which detects non-compliant messages across Teams and Outlook. You also see how Purview role groups keep investigators to least privilege, so monitoring never becomes surveillance. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

An Insider Risk policy (e.g. data theft by departing users), a Communication Compliance policy, and a documented review of their alerts under scoped roles.   (Tools: Microsoft Purview Insider Risk Management, Communication Compliance, role groups, pseudonymisation, alerts.)

**Step-by-step**

1. Confirm prerequisites and roles. Insider Risk and Communication Compliance are premium solutions; confirm your licensing, and note that they use dedicated role groups so only authorised investigators see cases.

   ```bash
   Purview -> Insider Risk Management (requires premium/E5 compliance)
   Role groups: Insider Risk Management (Analysts/Investigators); Communication Compliance
   ```

2. Set Insider Risk settings, including privacy. Turn on the settings and confirm pseudonymisation of usernames, so analysts see risk before identity — the privacy-by-design default.

   ```bash
   Purview -> Insider Risk Management -> Settings
   Privacy: 'Show anonymized versions of usernames' (pseudonymisation) = on
   Enable the analytics/indicators you need
   ```

3. Create an Insider Risk policy from a template that fits the scenario — for example detecting potential data theft by departing users, which links to HR-signalled leavers.

   ```bash
   Insider Risk Management -> Policies -> Create policy
   Template: 'Data theft by departing users' (or 'Data leaks')
   Select users/groups in scope and the indicators (e.g. downloads, USB copy, external share)
   ```

4. Review how Insider Risk surfaces work. Open Alerts and, if any exist, an example case, noting the triage flow: alert -> case -> investigation, all under pseudonymised identities until escalation.

   ```bash
   Insider Risk Management -> Alerts / Cases
   (Alerts populate as scoped activity occurs; review the triage flow.)
   ```

5. Create a Communication Compliance policy to detect non-compliant messages. Use a template (offensive language, or sensitive information in messages) scoped to reviewers.

   ```bash
   Purview -> Communication Compliance -> Policies -> Create policy
   Template: 'Detect inappropriate text' or 'Monitor for sensitive info'
   Scope: users/groups; Reviewers: a named reviewer
   Channels: Teams, Exchange
   ```

6. Review Communication Compliance alerts and the reviewer actions available (resolve, escalate, notify), noting that reviewers only see what their policy scopes.

   ```bash
   Communication Compliance -> Policies -> (policy) -> Pending / alerts
   Reviewer actions: Resolve, Escalate, Tag, Notify
   ```

7. Verify least privilege with role groups. Confirm that a user not in the Insider Risk or Communication Compliance role groups cannot open those cases — the compliance boundary that keeps monitoring lawful.

   ```bash
   Purview -> Roles & scopes -> Role groups
   Confirm only members of the relevant role group can access cases/alerts
   ```

8. Record the risk posture in your Runbook: the Insider Risk policy and that identities are pseudonymised, the Communication Compliance policy and its reviewer, and the role groups that scope access.

   ```bash
   Log: Lab 9 — Insider Risk 'departing users' policy live with pseudonymisation on; Communication Compliance policy with named reviewer; access limited to scoped role groups
   ```


**Test it**

You have finished when an Insider Risk policy and a Communication Compliance policy both exist and are scoped to the right users and reviewers, pseudonymisation is on for Insider Risk, and you can explain how role groups keep an unauthorised user out of the cases.

> **Note:** Full commands and screenshots are in labs/lab-09-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


## Topic 03 — Data Governance, Copilot Data Access and Oversharing Control  (Domain 2 · 35–40%)

Retention and Data Lifecycle Management · How Copilot accesses data via Microsoft Graph · Oversharing and permission control · DSPM for AI · Compliance Manager and Data Explorer · eDiscovery · SharePoint Advanced Management · Data Access Governance

**Key concepts**

- ('Retention policies', 'Rules that keep content for as long as it is needed and delete it when it is not, across Exchange, SharePoint, OneDrive and Teams.')
- ('Data Lifecycle Management', 'Retention labels, auto-application and disposition review turn retention from a blunt policy into a per-item lifecycle.')
- ('How Copilot accesses data', 'Copilot answers only from content the signed-in user can already access, retrieved through Microsoft Graph and the semantic index.')
- ('Microsoft Graph and the semantic index', 'The connective layer Copilot queries; if a user has permission to a file, Copilot can reason over it.')
- ('The oversharing problem', "Broad 'everyone' and 'anyone' permissions that were harmless when nobody searched them become a liability once Copilot can surface them instantly.")
- ('Permission controls against oversharing', 'Tightening default sharing, removing broad grants and using site access controls — before Copilot is enabled broadly.')
- ('DSPM for AI', 'Data Security Posture Management for AI discovers AI activity, flags risky prompts and sensitive-data exposure, and recommends controls.')
- ('Compliance Manager', 'A measured compliance score with improvement actions mapped to regulations and standards.')
- ('Content and Activity Explorer', 'Where classified and labelled content lives, and what is happening to it — the evidence base for governance.')
- ('eDiscovery and content search', 'Locating, holding and exporting content across the tenant for investigations and legal requests.')
- ('SharePoint Advanced Management', 'Reports and controls for oversharing, inactive sites, restricted access and site lifecycle — the toolkit for a Copilot-ready SharePoint.')
- ('Data Access Governance', 'SharePoint reports that surface the sites and files most exposed by broad permissions, so you can remediate the worst first.')
- ('Governance before rollout', 'Every oversharing control belongs in place before Copilot is switched on broadly, not after users notice what it can find.')


### Lab 10 — Retention Policies and Data Lifecycle Management

Learning outcome: Configure retention so content is kept as long as it is needed and deleted when it is not, using both policies and retention labels..

Goal: Governance is not only about protecting data — it is also about not keeping it forever. Retention reduces the surface Copilot can reach: content that has been disposed of cannot be surfaced. In this lab you create a retention policy across the main workloads, then a retention label with disposition review for a specific record type, and publish it. You see how Data Lifecycle Management turns a blunt keep-everything approach into a per-item lifecycle with defensible deletion. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A retention policy spanning Exchange, SharePoint, OneDrive and Teams, plus a published retention label with disposition review for a records category.   (Tools: Microsoft Purview Data Lifecycle Management, retention policies, retention labels, disposition review.)

**Step-by-step**

1. Decide the retention intent before configuring, in one line per data type, so the policy is defensible.

   ```bash
   Intent: keep client engagement records 7 years then dispose with review; keep Teams chat 1 year then delete.
   ```

2. Create a retention policy across workloads. In Data Lifecycle Management, create a policy that retains content for a set period across Exchange, SharePoint, OneDrive and Teams.

   ```bash
   Purview -> Data Lifecycle Management -> Policies -> Retention policies -> New
   Locations: Exchange mailboxes, SharePoint sites, OneDrive accounts, Teams channel/chat
   Retain for: e.g. 1 year, then (retain and delete / delete)
   ```

3. Create a retention label for a specific record type that needs a longer, reviewed lifecycle — for example client engagement records kept seven years.

   ```bash
   Purview -> Data Lifecycle Management -> Labels -> Create a label
   Retention: retain 7 years from when labelled/created
   At end of period: Trigger a disposition review
   ```

4. Add a disposition reviewer so deletion is a decision, not an accident. Assign a reviewer to the label's disposition stage.

   ```bash
   Retention label -> Disposition review -> add reviewer(s)
   (Reviewers act at the Records Management / Disposition surface.)
   ```

5. Publish the retention label so users and sites can apply it. Publish it to the Client Engagements site and the pilot users.

   ```bash
   Purview -> Data Lifecycle Management -> Label policies -> Publish labels
   Labels: the 7-year engagement-records label
   Locations: Client Engagements site; Copilot Pilot users
   ```

6. Apply the label to a document as a user and confirm the retention now governs that item.

   ```bash
   Client Engagements site -> a document -> Retention/Apply label -> engagement-records label
   ```

7. Explain the Copilot link in your Runbook: retention shrinks what exists to be surfaced, and disposition review means sensitive records are removed on a schedule rather than lingering where Copilot could reach them.

   ```bash
   Note: disposed content cannot be surfaced by Copilot; retention is part of reducing Copilot's data surface.
   ```

8. Record the lifecycle in your Runbook: the retention policy scope and period, the retention label and its disposition review, and where the label is published.

   ```bash
   Log: Lab 10 — retention policy across all four workloads; 7-year engagement-records label with disposition review published to Client Engagements
   ```


**Test it**

You have finished when a retention policy applies across Exchange, SharePoint, OneDrive and Teams, a retention label with disposition review is published and applied to a document, and you can explain how retention and disposition reduce the data surface Copilot can reach.

> **Note:** Full commands and screenshots are in labs/lab-10-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 11 — How Copilot Accesses Data — Graph, Permissions and the Oversharing Risk

Learning outcome: Trace how Copilot retrieves data through Microsoft Graph within user permissions, and demonstrate the oversharing risk on a real site..

Goal: This is the conceptual keystone of the whole course made concrete. Copilot never has its own god-mode access — it retrieves content through Microsoft Graph and the semantic index, strictly within what the signed-in user is already permitted to open. That sounds safe, and it is exactly why oversharing is dangerous: if a user can technically open a file because of a forgotten 'everyone' permission, Copilot will happily find and summarise it. In this lab you prove the mechanism, then manufacture and detect an oversharing case. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A demonstrated permission-trimming behaviour (a user only gets what they can access), plus an identified oversharing case on a SharePoint site and its remediation.   (Tools: Microsoft Graph, SharePoint permissions, sharing links, site access, semantic index (conceptual).)

**Step-by-step**

1. Establish the principle in your Runbook in one line: Copilot answers only from content the signed-in user can already access, retrieved via Microsoft Graph and the semantic index — it is permission-trimmed.

   ```bash
   Principle: Copilot = user's own access, retrieved through Graph. It never bypasses permissions.
   ```

2. Create the oversharing hazard deliberately, on a test site, so you can see and then fix it. On a test document library, add a 'People in your organisation' link or grant the 'Everyone except external users' claim.

   ```bash
   Client Engagements (or a test site) -> a sensitive document -> Share -> 'People in <org>' link
   (or Site permissions -> add 'Everyone except external users' to a library)
   ```

3. Show the consequence with two accounts. As a pilot user who should NOT have business access, confirm you can nonetheless open the file because of the broad link — this is precisely what Copilot would surface.
4. Locate the broad grant. Use the site's permissions and the 'Manage access' pane on the file to see exactly who has access and via which link or group.

   ```bash
   File -> Manage access -> Links / Direct access
   Site -> Settings -> Site permissions -> Advanced permissions settings
   ```

5. Remediate by least privilege. Remove the org-wide link (or the 'Everyone except external users' grant) and re-share to only the specific people who need it.

   ```bash
   File -> Manage access -> remove the broad link/grant
   Re-share: 'Specific people' -> the intended users only
   ```

6. Re-test that the unauthorised user can no longer open the file, proving the remediation closed the path Copilot would have used.
7. Note the pre-Copilot rule in your Runbook: broad grants that were harmless when nobody searched become high-impact the instant Copilot is enabled, so oversharing must be closed BEFORE broad rollout.

   ```bash
   Rule: close oversharing before enabling Copilot broadly; a 'harmless' org-wide link becomes a data-exposure the moment Copilot can find it.
   ```

8. Record the case in your Runbook: how you reproduced oversharing, how you detected it, and the least-privilege remediation you applied.

   ```bash
   Log: Lab 11 — demonstrated Copilot's permission-trimmed access; reproduced and remediated an org-wide-link oversharing case on Client Engagements
   ```


**Test it**

You have finished when you can show that a broad sharing link let an unintended user open a file, you removed the broad grant and re-shared to specific people, the unintended user is now denied, and your Runbook states why oversharing must be closed before Copilot rollout.

> **Note:** Full commands and screenshots are in labs/lab-11-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 12 — DSPM for AI, Compliance Manager and Data Explorer

Learning outcome: Use DSPM for AI to discover AI-related data risk, read Compliance Manager for improvement actions, and use the Explorers as your governance evidence base..

Goal: With permissions understood, you now turn on the tooling that watches AI-specific data risk and measures your overall posture. Data Security Posture Management for AI discovers where AI (including Copilot) is touching sensitive data and flags risky prompts and exposure. Compliance Manager scores your compliance and hands you prioritised improvement actions. Content Explorer and Activity Explorer are your evidence base — where classified content is, and what is happening to it. Together they tell you whether the tenant is genuinely Copilot-ready. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A DSPM for AI review with at least one recommendation noted, a Compliance Manager improvement action identified, and an Activity Explorer review of label activity.   (Tools: Microsoft Purview DSPM for AI, Compliance Manager, Content Explorer, Activity Explorer.)

**Step-by-step**

1. Open DSPM for AI and run the initial discovery. Review the recommendations it surfaces about AI data risk and Copilot readiness.

   ```bash
   Purview -> DSPM for AI (Data Security Posture Management for AI)
   -> Overview / Recommendations -> review and enable recommended policies
   ```

2. Turn on a DSPM for AI recommended policy — for example detecting sensitive info in AI prompts and responses, or a one-click policy set for securing Copilot.

   ```bash
   DSPM for AI -> Recommendations -> (e.g.) 'Detect risky interactions in AI apps' / 'Protect sensitive data referenced in Copilot' -> enable
   ```

3. Review AI activity reports to see how DSPM for AI reports prompts and responses interacting with sensitive data across Copilot and other AI apps.

   ```bash
   DSPM for AI -> Reports / Activity explorer -> filter to AI activity
   ```

4. Open Compliance Manager and read your compliance score and the assessment it maps to. Note that the score is driven by concrete improvement actions.

   ```bash
   Purview -> Compliance Manager -> Overview (compliance score)
   ```

5. Pick one improvement action, read what it requires, and note its point value and status. Link it back to something you already did (e.g. MFA, DLP) or plan to do.

   ```bash
   Compliance Manager -> Improvement actions -> (select one) -> read implementation and testing guidance
   ```

6. Use Activity Explorer to see what is happening to labelled content — label applied, changed, downgraded, or a DLP rule matched. This is your ongoing evidence of governance in action.

   ```bash
   Purview -> Information Protection -> Explorers -> Activity explorer
   Filter: activity type = 'Label applied' / 'Label changed' / 'DLP rule matched'
   ```

7. Confirm Content Explorer still reflects your labelling from Lab 7, closing the loop between classify, label and monitor.

   ```bash
   Purview -> Information Protection -> Explorers -> Content explorer -> filter by sensitivity label
   ```

8. Record the posture in your Runbook: the DSPM for AI recommendation you enabled, your Compliance Manager score and the action you chose, and that Activity Explorer confirms labelling is happening.

   ```bash
   Log: Lab 12 — DSPM for AI discovery run + 1 policy enabled; Compliance Manager score noted + 1 improvement action; Activity Explorer confirms label activity
   ```


**Test it**

You have finished when DSPM for AI has run its discovery and you have enabled at least one of its recommendations, you have identified a specific Compliance Manager improvement action with its point value, and Activity Explorer shows real label activity in your tenant.

> **Note:** Full commands and screenshots are in labs/lab-12-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 13 — eDiscovery, SharePoint Advanced Management and Data Access Governance

Learning outcome: Run an eDiscovery content search, and use SharePoint Advanced Management and Data Access Governance to find and remediate the tenant's worst oversharing..

Goal: This lab closes Domain 2 with the heavy machinery for finding data and finding exposure at scale. You run an eDiscovery content search to locate content across the tenant — the same capability used for investigations and legal holds. Then you use SharePoint Advanced Management and the Data Access Governance reports to surface the sites and files most exposed by broad permissions, and remediate the worst, so that when Copilot is switched on in Domain 3 it has nothing it should not find. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

An eDiscovery content search with results, a Data Access Governance report reviewed, and a remediation applied to the most over-permissioned site (e.g. restricted access or a policy).   (Tools: Microsoft Purview eDiscovery, content search, SharePoint Advanced Management, Data Access Governance reports, Restricted Access Control.)

**Step-by-step**

1. Run an eDiscovery content search to locate content across the tenant. Create a search with keywords or a sensitive info type across SharePoint, OneDrive and Exchange, and review the statistics.

   ```bash
   Purview -> eDiscovery -> (Standard) -> Cases -> create case -> Searches -> New search
   Conditions: keywords / sensitive info type
   Locations: SharePoint + OneDrive + Exchange -> run -> review statistics
   ```

2. Note what eDiscovery adds beyond search: the ability to place a hold and export results for an investigation or legal request, under scoped eDiscovery roles.

   ```bash
   eDiscovery case -> Holds (preserve content) ; Export (package results)
   Roles: eDiscovery Manager / Reviewer
   ```

3. Open SharePoint Advanced Management capabilities. Review the oversharing and governance reports it provides (requires the SharePoint Advanced Management license).

   ```bash
   SharePoint admin center -> Reports / Data access governance
   (SharePoint Advanced Management adds oversharing reports, restricted access control, inactive site policies)
   ```

4. Run a Data Access Governance report to find the most exposed sites — those with 'Everyone except external users' links or the widest sharing.

   ```bash
   SharePoint admin center -> Reports -> Data access governance
   Reports: 'Sharing links' (Anyone / People in org) ; 'Sensitivity labels' ; 'Permissioned users'
   Sort to find the worst-exposed sites
   ```

5. Pick the worst-exposed site and remediate it. Apply a control such as Restricted Access Control (limit the site to a defined group) or remove the broad links surfaced by the report.

   ```bash
   SharePoint admin center -> Active sites -> (worst site) -> Settings
   Apply: Restricted Access Control policy (allow only a specified group)
   or remediate the broad links from the DAG report
   ```

6. Apply an inactive-site or site-lifecycle policy to reduce future exposure from abandoned sites that accumulate stale, over-permissioned content.

   ```bash
   SharePoint admin center -> Policies -> Site lifecycle management / Inactive site policy -> configure
   ```

7. Re-run the Data Access Governance report (or note it will refresh) to confirm the remediated site is no longer among the worst-exposed, closing the loop.

   ```bash
   SharePoint admin center -> Reports -> Data access governance -> confirm the remediated site's exposure has dropped
   ```

8. Record the oversharing programme in your Runbook: the eDiscovery search you can run, the DAG reports you use, the site you remediated and how, and the lifecycle policy you set.

   ```bash
   Log: Lab 13 — eDiscovery content search run; DAG reports reviewed; worst site remediated with Restricted Access Control; inactive-site policy set. Tenant now Copilot-ready.
   ```


**Test it**

You have finished when an eDiscovery content search returns results across workloads, a Data Access Governance report has surfaced your most over-permissioned sites, and you have remediated at least one of them with a restricted-access control or by removing broad links — completing the tenant's Copilot readiness.

> **Note:** Full commands and screenshots are in labs/lab-13-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


## Topic 04 — Microsoft 365 Copilot and Agent Administration  (Domain 3 · 25–30%)

Copilot vs agents · Monthly vs pay-as-you-go licensing · Configurable features · License assignment and billing · Copilot Analytics and adoption · Prompt management · Agent creation, access and approval · Agent monitoring and lifecycle

**Key concepts**

- ('Built-in Copilot vs agents', 'Copilot is the assistant across Microsoft 365 apps; agents are scoped, purpose-built assistants you create for specific tasks and data.')
- ('Copilot capabilities', "Copilot Chat and the app experiences in Word, Excel, PowerPoint, Outlook and Teams, grounded in your organisation's data.")
- ('Configurable features', 'Researcher, Analyst and custom agents can be turned on or off; admins decide which capabilities users get.')
- ('Licensing models', 'A per-user monthly Copilot licence versus pay-as-you-go metered consumption for agents — each fits a different rollout.')
- ('Assigning Copilot licenses', 'Licences are assigned to users directly or by group, and gate who sees Copilot in the apps.')
- ('Billing policies', 'Pay-as-you-go requires an Azure subscription and a billing policy that scopes who may incur metered agent cost.')
- ('Copilot Analytics and adoption', 'Usage and adoption dashboards show who is using Copilot, how often, and where value is landing.')
- ('Prompt management', 'Saving, sharing, scheduling and deleting prompts; curated prompts speed adoption and keep usage on-pattern.')
- ('Configuring user access to agents', 'Admin controls decide which users may use, and which may build, agents.')
- ('Creating agents', 'Agents are built in Copilot Studio and the agent builder with instructions, knowledge and actions scoped to a task.')
- ('Agent approval', 'Agents typically pass through an approval process before they reach users, keeping ungoverned agents out.')
- ('Monitoring agent usage', 'Operational insights show agent usage, cost and health so you can manage agents as living services.')
- ('Agent lifecycle management', 'Publishing, updating, restricting and retiring agents — an agent is administered, not just created.')


### Lab 14 — Copilot vs Agents, Licensing Models and Assigning Licenses

Learning outcome: Distinguish built-in Copilot from agents, compare the licensing models, and assign Copilot licenses to your pilot group..

Goal: Now that the tenant is safe, you decide how Copilot is paid for and who gets it. First you pin down the difference between built-in Copilot — the assistant across the Microsoft 365 apps — and agents, the scoped assistants you build for specific tasks. Then you compare the two commercial models: a per-user monthly Copilot licence versus pay-as-you-go metered consumption for agents. Finally you assign Copilot licences to your pilot group, reusing the group-based licensing you set up in Lab 2. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A documented Copilot-vs-agents and monthly-vs-PAYG decision, and Microsoft 365 Copilot licences assigned to the pilot group (or the assignment walked through where licences are unavailable).   (Tools: Microsoft 365 admin center (Copilot, Billing, Licenses), group-based licensing, Copilot licensing models.)

**Step-by-step**

1. Write the Copilot-vs-agents distinction in your Runbook so the rest of the day is grounded.

   ```bash
   Built-in Copilot: assistant across Word/Excel/PowerPoint/Outlook/Teams + Copilot Chat, per-user licensed.
   Agents: scoped, purpose-built assistants you create (Copilot Studio / agent builder), often pay-as-you-go.
   ```

2. Compare the two licensing models and record when each fits.

   ```bash
   Monthly per-user Microsoft 365 Copilot: predictable cost for broad daily use in the apps.
   Pay-as-you-go (metered): agents/consumption billed to an Azure subscription; fits variable or pilot agent use.
   ```

3. Open the Copilot admin surface in the Microsoft 365 admin center and review the tenant's Copilot status, settings and available licences.

   ```bash
   Microsoft 365 admin center -> Copilot -> Overview / Settings
   Microsoft 365 admin center -> Billing -> Licenses -> Microsoft 365 Copilot
   ```

4. Confirm prerequisites for Copilot. Note the base licensing Copilot requires and that your Domain 1-2 hardening (identity, labels, DLP, oversharing) is the real prerequisite for a safe rollout.

   ```bash
   Prereqs: supported Microsoft 365 base license + Microsoft 365 Copilot add-on; Entra ID; and (best practice) the governance you built in Labs 3-13.
   ```

5. Assign Microsoft 365 Copilot licences to the pilot group using group-based licensing, so entitlement follows membership. If no Copilot licences exist, walk through the assignment surface and document the exact steps.

   ```bash
   Microsoft 365 admin center -> Teams & groups -> Copilot Pilot -> Licenses (or Entra -> Groups -> Copilot Pilot -> Licenses)
   Assign: Microsoft 365 Copilot
   ```

6. Verify the assignment. Confirm a pilot user shows the Copilot licence, and (if live) that Copilot now appears in their apps.

   ```bash
   Microsoft 365 admin center -> Users -> Active users -> (pilot user) -> Licenses and apps -> Microsoft 365 Copilot = on
   PowerShell: Get-MgUserLicenseDetail -UserId <pilot-user> | ? {$_.SkuPartNumber -like '*COPILOT*'}
   ```

7. Decide the rollout ring. Confirm the pilot group is the first ring and document the criteria to expand to the next ring (adoption, no DLP incidents, oversharing clean).

   ```bash
   Rollout rings: Ring 0 = Copilot Pilot -> Ring 1 = a business unit -> Org-wide, gated on adoption + clean DLP/oversharing.
   ```

8. Record the licensing decision in your Runbook: the Copilot-vs-agents and monthly-vs-PAYG choices, the licences assigned to the pilot group, and the ring plan.

   ```bash
   Log: Lab 14 — Copilot licensing model chosen; Copilot add-on assigned to Copilot Pilot via group-based licensing; staged ring plan documented
   ```


**Test it**

You have finished when your Runbook clearly distinguishes built-in Copilot from agents and monthly from pay-as-you-go licensing, Microsoft 365 Copilot is assigned to the pilot group (or the assignment path is documented step-by-step), and you can verify a pilot user's Copilot entitlement.

> **Note:** Full commands and screenshots are in labs/lab-14-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 15 — Configure Copilot Features and Manage Billing Policies

Learning outcome: Configure which Copilot features users get, and set up a pay-as-you-go billing policy for metered agent consumption..

Goal: With licences assigned, you now decide what Copilot actually does in your tenant and how metered usage is paid for. You review the configurable Copilot features — capabilities such as Researcher and Analyst, web search grounding, and which agents users may access — and set them to match your governance stance. Then you set up the commercial plumbing for pay-as-you-go: linking an Azure subscription and creating a billing policy that scopes who may incur metered agent cost, so consumption never runs unbounded. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A configured Copilot feature set (e.g. Researcher/Analyst and web-search grounding decisions) and a pay-as-you-go billing policy scoping metered consumption to defined users.   (Tools: Microsoft 365 admin center (Copilot settings), Copilot feature controls, Azure subscription, pay-as-you-go billing policy.)

**Step-by-step**

1. Review the configurable Copilot features in the admin center and record which you will enable for the pilot.

   ```bash
   Microsoft 365 admin center -> Copilot -> Settings
   Examples: Copilot web search grounding on/off; access to specific agents; Researcher and Analyst availability
   ```

2. Decide and set web-search grounding. Choose whether Copilot may ground answers on the web for the pilot, aligning with your data-governance posture, and apply the setting.

   ```bash
   Copilot -> Settings -> Web search (Bing) grounding -> set per your policy
   (Off = answers only from tenant + model; On = also public web.)
   ```

3. Decide availability of the built-in reasoning agents (Researcher and Analyst) for the pilot, and note the rationale.

   ```bash
   Copilot -> Settings / Agents -> Researcher, Analyst -> enable for pilot (or hold) with a documented reason
   ```

4. Turn to billing for agents. Confirm an Azure subscription is available (or create a trial/pay-as-you-go subscription) to receive metered consumption charges.

   ```bash
   Azure portal -> Subscriptions -> confirm/create a subscription for metered Copilot/agent consumption
   ```

5. Create a pay-as-you-go billing policy that scopes who can incur metered cost, so only intended users/agents consume against the subscription.

   ```bash
   Microsoft 365 admin center -> Copilot -> Billing / Setup -> create billing policy
   Link the Azure subscription; scope the policy to Copilot Pilot (and/or specific agents)
   ```

6. Confirm the scope. Verify the billing policy applies to the pilot group and not the whole tenant, so consumption is bounded during the pilot.

   ```bash
   Copilot -> Billing -> (policy) -> Assigned to: Copilot Pilot -> confirm scope
   ```

7. Document a cost guardrail. Note where you would monitor consumption and what threshold would trigger review, so metered agent use cannot surprise finance.

   ```bash
   Guardrail: review metered consumption weekly during pilot; investigate if it exceeds the agreed pilot budget.
   ```

8. Record the configuration in your Runbook: the Copilot features enabled/disabled and why, the Azure subscription linked, and the billing policy scope and guardrail.

   ```bash
   Log: Lab 15 — Copilot features configured for pilot (web grounding, Researcher/Analyst decisions); PAYG billing policy linked to Azure and scoped to Copilot Pilot with a weekly cost review
   ```


**Test it**

You have finished when Copilot feature settings are configured deliberately for the pilot with documented reasons, a pay-as-you-go billing policy is linked to an Azure subscription and scoped to the pilot group (not the whole tenant), and your Runbook records a consumption guardrail.

> **Note:** Full commands and screenshots are in labs/lab-15-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 16 — Copilot Analytics, Adoption and Prompt Management

Learning outcome: Measure Copilot usage and adoption, and manage the prompt library that keeps usage effective and on-pattern..

Goal: A rollout you cannot measure is a rollout you cannot defend, so this lab is about visibility and enablement. You open Copilot Analytics and the adoption dashboards to see who is using Copilot, how often and where value is landing, and you learn to read the signals that tell you a ring is ready to expand. Then you manage prompts — saving, sharing, scheduling and deleting them — because a curated prompt library is the fastest way to lift adoption and keep people using Copilot well. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A read of the Copilot adoption dashboard with the key metrics noted, and a managed prompt library (a shared prompt created, and the save/share/schedule/delete controls understood).   (Tools: Copilot Analytics, Viva Insights adoption dashboard, Microsoft 365 admin center usage reports, prompt gallery and management.)

**Step-by-step**

1. Open the Copilot usage and adoption reporting in the admin center and note the headline metrics: enabled users, active users and usage by app.

   ```bash
   Microsoft 365 admin center -> Reports -> Usage -> Microsoft 365 Copilot
   (also Copilot -> Overview for adoption at a glance)
   ```

2. Open the richer Copilot Analytics / Viva adoption dashboard if available, and identify the metrics that indicate real adoption versus mere licence assignment.

   ```bash
   Copilot Analytics (Viva Insights) -> adoption dashboard
   Read: active users trend, actions taken, per-app usage, retention
   ```

3. Define your ring-expansion signal from these metrics, and record it, so expansion is data-driven not calendar-driven.

   ```bash
   Expansion signal: e.g. >=70% of Ring 0 active weekly for 3 weeks AND zero unresolved DLP incidents -> expand to Ring 1.
   ```

4. Turn to prompts. Open the prompt gallery and review how prompts are provided and discovered by users.

   ```bash
   Microsoft 365 Copilot -> prompt gallery (in Copilot Chat / admin-curated prompts)
   ```

5. Create and share a prompt for the pilot. Save a useful, scenario-relevant prompt and share it so pilot users can find and reuse it.

   ```bash
   Copilot Chat -> a good prompt -> Save
   Share the saved prompt with Copilot Pilot (or submit for the admin-curated gallery)
   Example: 'Summarise this client engagement letter and list the deliverables and deadlines.'
   ```

6. Practise the full prompt lifecycle: save, share, schedule (where supported) and delete, so you can curate the library over time.

   ```bash
   Prompt controls: Save -> Share -> Schedule (if available) -> Delete
   Remove low-quality or outdated prompts so the library stays trustworthy.
   ```

7. Tie adoption to governance in one line: rising adoption must be watched alongside DLP and oversharing signals, not celebrated on its own.

   ```bash
   Note: review adoption together with DLP alerts and Data Access Governance each cycle.
   ```

8. Record the adoption and prompt approach in your Runbook: the metrics you track, your expansion signal, and the curated prompt(s) you shared.

   ```bash
   Log: Lab 16 — Copilot adoption metrics tracked; data-driven ring-expansion signal defined; curated prompt created and shared to Copilot Pilot
   ```


**Test it**

You have finished when you can read the Copilot adoption metrics for your tenant and state a data-driven signal for expanding the rollout, and you have created and shared at least one curated prompt and can describe the save/share/schedule/delete lifecycle.

> **Note:** Full commands and screenshots are in labs/lab-16-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 17 — Create an Agent, Configure Access and Run It Through Approval

Learning outcome: Build a scoped agent with instructions, knowledge and actions, configure who may use it, and take it through the approval process..

Goal: This is the build lab of Domain 3. You create a first custom agent for a real task from the scenario — for example an agent that answers questions from the firm's approved engagement templates and policies — giving it clear instructions, a scoped knowledge source, and only the actions it needs. Crucially, you scope who may use it and run it through the approval process, because an ungoverned agent that anyone can build and publish is exactly the risk this course exists to prevent. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

A working, scoped agent (instructions + grounded knowledge + least-privilege actions), user-access configured to the pilot group, and the agent submitted through the approval process.   (Tools: Copilot Studio / agent builder, agent instructions and knowledge, actions, user access controls, agent approval workflow.)

**Step-by-step**

1. Confirm who is allowed to build agents. In the admin controls, check that agent creation is limited to authorised users (not everyone), matching least privilege.

   ```bash
   Microsoft 365 admin center -> Copilot -> Settings/Agents -> who can create/build agents
   Copilot Studio admin controls -> environment and maker permissions
   ```

2. Define the agent's job in one line before building — scope is what keeps an agent reliable and safe.

   ```bash
   Agent purpose: 'Engagement Assistant — answers staff questions using only the firm's approved engagement templates and policy library.'
   ```

3. Create the agent in Copilot Studio / the agent builder, and give it clear instructions (role, what it may and may not do, tone, and a refusal rule for out-of-scope questions).

   ```bash
   Copilot Studio -> Create -> New agent (or Copilot -> agent builder)
   Instructions: role = engagement assistant; answer only from provided knowledge; if unknown, say so and point to the policy owner.
   ```

4. Add a scoped knowledge source — a specific SharePoint site or document library — NOT the whole tenant, so the agent grounds only on approved content.

   ```bash
   Agent -> Knowledge -> add source
   Scope: the 'Client Engagements' policy library (a specific site/library), not 'all of SharePoint'.
   ```

5. Add only the actions the agent needs, if any, and avoid write or high-privilege actions for a first agent. Prefer read-only grounding.

   ```bash
   Agent -> Actions -> add only what is required (ideally none/read-only for v1)
   Avoid actions that send mail or modify records in a first agent.
   ```

6. Test the agent in the maker canvas. Ask an in-scope question and confirm a grounded answer, then an out-of-scope question and confirm it refuses or defers.

   ```bash
   Copilot Studio -> Test
   In-scope: 'What are the standard deliverables in our audit engagement letter?' -> grounded answer
   Out-of-scope: 'What is the CEO's salary?' -> refusal/defer
   ```

7. Configure user access so only the pilot group can use the agent, keeping the blast radius small.

   ```bash
   Agent -> Share / Access -> add Copilot Pilot only (not the whole organisation)
   ```

8. Submit the agent through the approval process before it goes to users, so an admin reviews and approves it. Note who the approver is and what they check.

   ```bash
   Publish/Submit for admin approval
   Microsoft 365 admin center -> Copilot -> Agents -> Pending approval -> (approver reviews scope, knowledge, actions, access) -> Approve
   (Enable agent submission/approval in Copilot settings if not already on.)
   ```

9. Record the agent in your Runbook: its purpose and scope, its knowledge source and actions, who may use it, and that it passed approval.

   ```bash
   Log: Lab 17 — 'Engagement Assistant' agent built with scoped knowledge, read-only, shared to Copilot Pilot only, and approved via the agent approval process
   ```


**Test it**

You have finished when your agent answers an in-scope question from its scoped knowledge and refuses an out-of-scope one, access is limited to the pilot group, and the agent has been taken through the approval process rather than published ungoverned.

> **Note:** Full commands and screenshots are in labs/lab-17-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


### Lab 18 — Monitor Agent Usage, Operational Insights and Lifecycle

Learning outcome: Monitor an agent's usage, cost and health, and manage its full lifecycle — update, restrict and retire — so agents stay governed after launch..

Goal: An agent is a service, not a one-off build, so this final lab is about running it responsibly for the long term. You open the operational insights for your agent to see its usage, cost and health, and decide what 'healthy' looks like. Then you walk the rest of the lifecycle: publishing an update, restricting or disabling an agent that misbehaves, and retiring one that is no longer needed. You close the course by assembling your Copilot Administration Runbook into a rollout pack. RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot Administration Runbook and relied on by the labs that follow.

**What you'll build**

An agent-monitoring review (usage, cost, health), a practised lifecycle action (update and restrict/retire), and a completed Copilot Administration Runbook assembled into a rollout pack.   (Tools: Copilot/agent operational insights, usage and cost monitoring, agent lifecycle (publish, update, restrict, retire), Copilot Administration Runbook.)

**Step-by-step**

1. Open the operational insights for agents and read your agent's usage — sessions, active users and top questions — so you know whether it is actually used.

   ```bash
   Microsoft 365 admin center -> Copilot -> Agents -> (your agent) -> Insights / Usage
   (or Copilot Studio -> Analytics for the agent)
   ```

2. Review agent cost against the pay-as-you-go billing policy from Lab 15, confirming metered consumption is within the pilot guardrail.

   ```bash
   Copilot -> Billing / consumption reports -> filter to the agent
   Compare against the weekly guardrail set in Lab 15.
   ```

3. Assess agent health and quality. Review unanswered or deflected questions and any error signals, and note one improvement to the agent's instructions or knowledge.

   ```bash
   Agent analytics -> unresolved/deflected questions, satisfaction, errors
   Improvement: e.g. add a missing policy doc to knowledge, or tighten the refusal instruction.
   ```

4. Publish an update. Make the improvement to instructions or knowledge and re-publish, showing that updates are versioned and go through the same controls.

   ```bash
   Copilot Studio -> edit the agent -> Publish (new version)
   Confirm the update reaches only the scoped Copilot Pilot users.
   ```

5. Practise restricting an agent. Disable or restrict access to the agent as you would if it misbehaved, then re-enable it — the control you need for incident response.

   ```bash
   Agent -> Access/Settings -> disable or restrict to a smaller group -> confirm users lose access -> re-enable
   ```

6. Practise retiring an agent. Walk through removing/retiring an agent that is no longer needed, so ungoverned, forgotten agents do not accumulate.

   ```bash
   Microsoft 365 admin center -> Copilot -> Agents -> (an agent) -> Remove/Retire
   Document: owner sign-off, knowledge handling, and communication before retirement.
   ```

7. Define the ongoing agent governance cadence in your Runbook, so every agent is reviewed on a schedule rather than left to drift.

   ```bash
   Cadence: monthly agent review — usage, cost, health, access still appropriate, retire if unused for N months.
   ```

8. Assemble the rollout pack. Consolidate your Copilot Administration Runbook: tenant/identity hardening, data governance, oversharing remediation, Copilot licensing and configuration, adoption, and the agent's build/approval/monitoring record.

   ```bash
   Runbook contents: Labs 1-5 identity+security; 6-9 information protection; 10-13 governance+oversharing; 14-16 Copilot licensing+adoption; 17-18 agent build+lifecycle.
   ```

9. Record the close-out in your Runbook: the agent's monitoring baseline, the lifecycle actions you practised, the governance cadence, and that the rollout pack is complete.

   ```bash
   Log: Lab 18 — agent usage/cost/health reviewed; update published; restrict and retire practised; monthly agent-governance cadence set; Copilot Administration Runbook assembled as the rollout pack
   ```


**Test it**

You have finished when you can read your agent's usage, cost and health, you have published an update and practised restricting and retiring an agent, you have set a recurring agent-governance cadence, and your Copilot Administration Runbook is assembled as a complete rollout pack covering all four days.

> **Note:** Full commands and screenshots are in labs/lab-18-*.md. Use only a tenant and data you are authorised to administer. Never place real client personal or financial data in a sandbox, and keep administrator credentials in a password manager — never in a document, a screenshot or a prompt.

---


## Wrap-Up

Across four days you have taken a Microsoft 365 tenant from unmanaged to Copilot-ready — hardened identity, governed and labelled data, closed oversharing, then licensed, deployed and monitored Copilot and a first agent.

**What you configured**

- A mapped set of admin centers and a licensing model that grants the right features.
- Entra identity protection — MFA, Conditional Access and just-in-time admin with PIM.
- Defender XDR threat protection and a measured, improved Identity Secure Score.
- Purview information protection — sensitivity labels, DLP, retention, Insider Risk Management and Communication Compliance.
- Oversharing brought under control with DSPM for AI, SharePoint Advanced Management and Data Access Governance.
- Copilot licensed and deployed, adoption measured, and a first agent created, approved and monitored.

**What to do next**

- Run the oversharing and Data Access Governance reports monthly and remediate the worst sites first.
- Expand Copilot from the pilot group in staged rings, reviewing adoption and DLP alerts at each ring.
- Review Identity Secure Score and Compliance Manager scores each month and action the top recommendations.
- Govern every new agent through the same approval and lifecycle process before it reaches users.

---


## Next Steps

- Apply the same hardening sequence — identity, then data, then oversharing, then Copilot — to your production tenant.
- Keep sensitivity labels and DLP policies current as new client data types appear.
- Review Copilot adoption analytics and prompt libraries each month and coach low-adoption teams.
- Put every new agent through approval, monitor its usage and cost, and retire agents that are no longer used.


## Glossary

- **Admin center** — A web portal for administering one part of Microsoft 365 — Microsoft 365, Exchange, SharePoint, Teams, Entra, Defender or Purview.
- **Agent** — A scoped, purpose-built Copilot assistant created with instructions, knowledge and actions for a specific task.
- **App registration** — A record in Microsoft Entra ID that lets an application or agent authenticate and request delegated or application permissions.
- **Communication Compliance** — A Microsoft Purview solution that detects inappropriate or non-compliant messages across Teams, Outlook and other channels.
- **Compliance Manager** — A Microsoft Purview tool that gives a measured compliance score with improvement actions mapped to regulations.
- **Conditional Access** — An Entra policy engine that grants, blocks or challenges access based on user, device, location and risk.
- **Content Explorer** — A Purview view of where classified and labelled content lives across the tenant.
- **Copilot** — Microsoft 365 Copilot — the AI assistant across Microsoft 365 apps, grounded in your organisation's data.
- **Copilot Studio** — The low-code environment for building, publishing and managing custom agents.
- **Data Access Governance** — SharePoint reports that surface the sites and files most exposed by broad permissions.
- **Data Lifecycle Management** — The Purview solution for retaining and deleting content with retention labels, policies and disposition review.
- **DLP** — Data Loss Prevention — policies that detect and stop sensitive data leaving through email, Teams, endpoints and the cloud.
- **DSPM for AI** — Data Security Posture Management for AI — discovers AI activity and sensitive-data exposure and recommends controls.
- **eDiscovery** — Locating, holding, searching and exporting content across the tenant for investigations and legal requests.
- **Enterprise application** — The instance of an app in your tenant to which users are assigned and permissions are consented.
- **Identity Secure Score** — A measured percentage of recommended identity protections in place, with prioritised actions to improve it.
- **Insider Risk Management** — A Purview solution that detects risky user activity using pseudonymised signals.
- **License** — An assignment that grants a user a set of Microsoft 365 services and features, including Copilot.
- **Microsoft Defender XDR** — Correlated threat protection across identity, endpoints, email and cloud apps in one portal.
- **Microsoft Entra ID** — Microsoft's cloud identity service — users, groups, roles, authentication and Conditional Access.
- **Microsoft Graph** — The API layer through which Copilot retrieves the content a signed-in user is permitted to access.
- **Microsoft Purview** — The unified data governance and compliance suite spanning protection, DLP, retention and risk.
- **MFA** — Multifactor authentication — requiring a second factor beyond a password to sign in.
- **Oversharing** — Content shared far more broadly than intended, which Copilot can surface instantly once enabled.
- **PIM** — Privileged Identity Management — just-in-time, approval-gated activation of administrator roles.
- **Retention policy** — A rule that keeps content for as long as it is needed and deletes it when it is not.
- **Semantic index** — The index over your organisation's content that Copilot queries within a user's permissions.
- **Sensitivity label** — A Purview label that classifies and protects content with encryption, marking and usage rights.
- **SharePoint Advanced Management** — Reports and controls for oversharing, inactive sites, restricted access and site lifecycle.
- **Single sign-on** — One authenticated identity reaching many applications without signing in again to each.
- **Zero Trust** — The security model of verify explicitly, use least-privilege access and assume breach.
