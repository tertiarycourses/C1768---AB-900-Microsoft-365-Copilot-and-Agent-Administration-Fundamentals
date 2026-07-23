"""
Domain 1 — Microsoft 365 Core Services, Identity and Security (Topic 01). Labs 1-5.

THE TENANT YOU HARDEN ALL COURSE STARTS HERE, IN LAB 1.

Every lab in this course administers ONE Microsoft 365 tenant. You provision it in
Lab 1, map its admin centers and objects, then spend the next four days making it
safe for Copilot — hardening identity, governing data, closing oversharing, and
finally licensing and monitoring Copilot and a first agent. Every setting is
recorded in a Copilot Administration Runbook you carry from lab to lab.

A worked reference scenario (Straits Advisory Group, a Singapore professional-
services firm) is supplied throughout for learners who cannot use a tenant of
their own, or who would rather not use their employer's tenant.
"""

# ---------------------------------------------------------------- shared scenario
SCENARIO = (
    "Straits Advisory Group is a Singapore professional-services firm of about 480 staff "
    "across audit, tax and advisory. Leadership wants to roll out Microsoft 365 Copilot to "
    "raise productivity, but the firm holds highly confidential client financial data, and its "
    "SharePoint has grown for a decade with broad 'everyone' sharing that nobody has cleaned up. "
    "Your job, as the Microsoft 365 and Copilot administrator, is to make the tenant safe for "
    "Copilot BEFORE switching it on: harden identity and access, govern and label the data, close "
    "down oversharing, then license, deploy and monitor Copilot and a first custom agent. "
    "Use this reference scenario only if you cannot use a Microsoft 365 sandbox tenant of your "
    "own; your own tenant is always preferred."
)

PROJECT_NOTE = (
    "RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot "
    "Administration Runbook and relied on by the labs that follow."
)

DOMAIN1 = [
 dict(
 num=1, topic=1,
 title="Provision Your Microsoft 365 Tenant and Map the Admin Centers",
 objective="Establish an administrable Microsoft 365 tenant, tour the core admin centers, and map the objects and services each one owns.",
 desc="This is the foundation lab, and the tenant you set up here is the one you harden for the "
      "next four days. First you get a real Microsoft 365 tenant you can administer — a free E5 "
      "trial or a Developer Program sandbox — and confirm you hold an administrator role. Then you "
      "tour the five admin centers you will live in (Microsoft 365, Exchange, SharePoint, Teams "
      "and Entra) and learn which objects each one owns, because knowing where a setting lives is "
      "half of administration. Finally you start your Copilot Administration Runbook, the record "
      "every later lab writes into. " + PROJECT_NOTE,
 build="A signed-in, administrable Microsoft 365 tenant; a one-page map of the five admin centers and the objects each owns; and a started Copilot Administration Runbook.",
 services="Microsoft 365 admin center, Exchange admin center, SharePoint admin center, Teams admin center, Microsoft Entra admin center, Microsoft Graph PowerShell",
 steps=[
   ("Get an administrable Microsoft 365 tenant. Preferred: your own. Fallback: sign up for a free Microsoft 365 E5 trial, or join the Microsoft 365 Developer Program for a sandbox pre-loaded with sample users and data. Sign in at the admin center with your administrator account.",
    "Microsoft 365 admin center: https://admin.microsoft.com\nMicrosoft 365 Developer Program: https://developer.microsoft.com/microsoft-365/dev-program\nUse an account dedicated to this course — never a shared production admin login."),
   ("Confirm your account actually holds administrative rights. In the Microsoft 365 admin center open Users, then Active users, select your account and read its assigned roles. You need Global Administrator (or the more scoped roles the labs call out) to complete the course.",
    "Microsoft 365 admin center -> Users -> Active users -> (your account) -> Roles\nExpected: Global Administrator, or the equivalent scoped admin roles"),
   ("Open each admin center once from the app launcher or the left-hand 'Show all' menu, and note the direct URL of each. These five portals are where every setting in this course lives.",
    "Microsoft 365 admin center : https://admin.microsoft.com\nExchange admin center    : https://admin.exchange.microsoft.com\nSharePoint admin center  : https://<tenant>-admin.sharepoint.com\nTeams admin center       : https://admin.teams.microsoft.com\nMicrosoft Entra admin center : https://entra.microsoft.com"),
   ("Build a one-line 'who owns what' map in your Runbook. For each admin center, write the primary objects it owns, so that later you always know where to go.",
    "Microsoft 365 admin center : users, groups, licenses, tenant-wide settings, service health\nExchange admin center    : mailboxes, mail flow, transport rules\nSharePoint admin center  : sites, sharing controls, Data Access Governance\nTeams admin center       : teams, meeting and messaging policies\nEntra admin center       : identities, roles, authentication, Conditional Access"),
   ("Look at the core objects themselves. In the Microsoft 365 admin center, open Users and then Teams & groups, and note how a user, a group, a license and a group-owned site/team are distinct objects that policies later target.",
    "Microsoft 365 admin center -> Users -> Active users\nMicrosoft 365 admin center -> Teams & groups -> Active teams & groups"),
   ("Create a pilot group you will reuse all course. Make a security group named 'Copilot Pilot' and add two or three test users to it. Later labs assign licenses, Conditional Access and Copilot to this group rather than to individuals.",
    "Microsoft 365 admin center -> Teams & groups -> Active teams & groups -> Add a group\nType: Security\nName: Copilot Pilot\nMembers: 2-3 test users"),
   ("Optional but recommended: connect with Microsoft Graph PowerShell and read the tenant back, so you have a scriptable way to verify settings in later labs.",
    "Install-Module Microsoft.Graph -Scope CurrentUser\nConnect-MgGraph -Scopes \"User.Read.All\",\"Group.Read.All\",\"Organization.Read.All\"\nGet-MgOrganization | Format-List DisplayName, Id\nGet-MgGroup -Filter \"displayName eq 'Copilot Pilot'\" | Format-List DisplayName, Id"),
   ("Start your Copilot Administration Runbook as a document you keep open for the whole course. Record the tenant name and ID, your admin account, the admin-center map, and the Copilot Pilot group. Every lab from here adds a dated entry.",
    "COPILOT ADMINISTRATION RUNBOOK\nTenant: <tenant name>   Tenant ID: <guid>\nAdmin account: <YOUR_ADMIN_UPN>\nAdmin centers: (the map from the step above)\nPilot group: Copilot Pilot (<group id>)\nLog: Lab 1 — tenant provisioned and admin centers mapped"),
 ],
 test="You have finished when you can sign in to all five admin centers, your account shows an administrator role, the 'Copilot Pilot' security group exists with members, and your Runbook records the tenant details and the admin-center-to-object map.",
 ),

 dict(
 num=2, topic=1,
 title="Licensing and Feature Accessibility",
 objective="Explain how license types govern which features appear, and assign and verify the licenses this course depends on.",
 desc="A Microsoft 365 feature only exists for a user if their assigned license includes it — and "
      "this is the single most common reason an admin cannot find a setting a colleague can. In "
      "this lab you inventory the licenses in your tenant, see how a base license (such as "
      "Microsoft 365 E5) unlocks Entra ID P2, Defender and premium Purview, and how Microsoft 365 "
      "Copilot is a separate add-on on top of that. You then assign licenses to your pilot group "
      "and prove that feature access follows the license. " + PROJECT_NOTE,
 build="A license inventory for your tenant, licenses assigned to the pilot group by group-based licensing, and a documented map of which capability each license unlocks.",
 services="Microsoft 365 admin center (Billing, Licenses), group-based licensing, Microsoft Graph PowerShell",
 steps=[
   ("Inventory what you have. In the Microsoft 365 admin center open Billing, then Licenses, and list each subscription, how many seats it has and how many are assigned. This is the menu of features your tenant can actually grant.",
    "Microsoft 365 admin center -> Billing -> Licenses"),
   ("Map licenses to capabilities in your Runbook so you never hunt for a missing feature again. Record which base and add-on licenses unlock the tools this course uses.",
    "Microsoft 365 E3/E5     : core Office, SharePoint, Teams, Exchange\nEntra ID P1/P2          : Conditional Access (P1), PIM & risky sign-ins (P2)\nMicrosoft 365 E5 / add-ons : Defender XDR, premium Purview (Insider Risk, Comms Compliance, DSPM for AI)\nMicrosoft 365 Copilot   : separate per-user add-on, required for Copilot in the apps\nSharePoint Advanced Management : oversharing reports and controls"),
   ("Open one subscription and expand its service plans to see that a 'license' is really a bundle of individual services you can switch on or off per user.",
    "Microsoft 365 admin center -> Billing -> Licenses -> (a subscription) -> ...or per user under Active users -> Licenses and apps"),
   ("Assign licenses to the pilot group with group-based licensing, so membership drives entitlement instead of manual per-user assignment. Assign your base license to the Copilot Pilot group.",
    "Microsoft 365 admin center -> Teams & groups -> Active teams & groups -> Copilot Pilot -> ... \n(or Entra admin center -> Groups -> Copilot Pilot -> Licenses -> Assignments)\nAssign: Microsoft 365 E5 (or your base license)"),
   ("Prove feature access follows the license. Sign in as a pilot user (or view their account) and confirm the licensed apps and services now appear; then look at an unlicensed test user and confirm the same feature is absent.",
    "Microsoft 365 admin center -> Users -> Active users -> (pilot user) -> Licenses and apps\nCompare with an unlicensed user: the licensed services are missing"),
   ("Locate where Microsoft 365 Copilot licenses live, so you know the assignment surface before Day 4. If you have Copilot licenses, note the seat count; if not, note that the Copilot labs will be configuration-and-document walkthroughs.",
    "Microsoft 365 admin center -> Billing -> Licenses -> Microsoft 365 Copilot\nor Copilot admin surface: Microsoft 365 admin center -> Copilot"),
   ("Verify license assignment in PowerShell so you have an auditable check. List the licenses (SKUs) in the tenant and confirm a pilot user is assigned.",
    "Get-MgSubscribedSku | Select-Object SkuPartNumber, ConsumedUnits, @{n='Enabled';e={$_.PrepaidUnits.Enabled}}\nGet-MgUserLicenseDetail -UserId <pilot-user-UPN> | Select-Object SkuPartNumber"),
   ("Record the outcome in your Runbook: the subscriptions held, what each unlocks, that the pilot group is licensed by group-based licensing, and whether Copilot licenses are available in your tenant.",
    "Log: Lab 2 — license inventory captured; pilot group licensed via group-based licensing; Copilot add-on availability = <yes/no>"),
 ],
 test="You have finished when the Copilot Pilot group has a base license assigned by group-based licensing, a pilot user shows the licensed services while an unlicensed user does not, and your Runbook maps each license to the capabilities it unlocks.",
 ),

 dict(
 num=3, topic=1,
 title="SharePoint Site Roles, Permissions and Sharing",
 objective="Configure SharePoint site roles and permission levels, and set tenant and site sharing so you can reason about what Copilot could surface.",
 desc="Copilot answers from content a user can already open, and in most organisations that content "
      "lives in SharePoint and OneDrive. So before you touch Copilot you must understand SharePoint's "
      "permission model: owners, members and visitors mapped to permission levels, and the sharing "
      "links that quietly widen access. In this lab you create a site, work its role groups, and set "
      "tenant- and site-level sharing to sensible defaults — the first, decisive step against the "
      "oversharing you will hunt down on Day 3. " + PROJECT_NOTE,
 build="A SharePoint team site with owners, members and visitors correctly assigned, tenant sharing set to a safe default, and a documented view of default sharing links.",
 services="SharePoint admin center, SharePoint site permissions, sharing links, Microsoft 365 groups",
 steps=[
   ("Create a team site to work with. In the SharePoint admin center open Sites, then Active sites, and create a site named 'Client Engagements' owned by a pilot user.",
    "SharePoint admin center -> Sites -> Active sites -> Create -> Team site\nName: Client Engagements   Owner: <pilot user>"),
   ("Open the site's permissions and identify the three default role groups and the permission level each carries. This owner/member/visitor split is the model every SharePoint site uses.",
    "Site -> Settings (gear) -> Site permissions\nOwners  -> Full Control\nMembers -> Edit\nVisitors -> Read"),
   ("Add users to the correct role, deliberately. Put a pilot user in Members (Edit) and another in Visitors (Read), and confirm you would never place ordinary users in Owners.",
    "Site -> Site permissions -> Add members / Share site\nMember -> Edit;  Visitor -> Read"),
   ("Inspect how sharing links widen access beyond these groups. Open a document, choose Share, and read the link types — 'Anyone', 'People in your organisation', and 'Specific people' — noting that 'Anyone' and org-wide links are the classic oversharing sources.",
    "Document -> Share -> Link settings\nAnyone with the link        -> anonymous, highest risk\nPeople in <org> with the link -> everyone internal can open\nSpecific people             -> least privilege"),
   ("Set safe tenant-level sharing defaults. In the SharePoint admin center set the external sharing level and change the default sharing link to the least-permissive option, so new links do not silently grant broad access.",
    "SharePoint admin center -> Policies -> Sharing\nExternal sharing: set to 'New and existing guests' or tighter for the course\nDefault link type: 'Specific people'\nDefault link permission: 'View'"),
   ("Set site-level sharing on the Client Engagements site to match or tighten the tenant default, showing that a sensitive site can be more restrictive than the tenant.",
    "SharePoint admin center -> Sites -> Active sites -> Client Engagements -> Sharing\nSet to 'Only people in your organization' or tighter"),
   ("Check the effect from a user's seat. As the Read-only visitor, confirm you can open but not edit, and as a non-member confirm you cannot reach the site at all unless a link was shared.", ""),
   ("Record the permission and sharing decisions in your Runbook — the site's role assignments, the tenant default link type, and the sites you have marked as sensitive for later oversharing review.",
    "Log: Lab 3 — SharePoint roles set (owner/member/visitor); tenant default link = Specific people/View; Client Engagements marked sensitive for Day 3 oversharing review"),
 ],
 test="You have finished when the Client Engagements site has owners, members and visitors assigned to the right permission levels, the tenant default sharing link is 'Specific people', and you can explain how an 'Anyone' or org-wide link would let Copilot surface a file to someone who was never meant to see it.",
 ),

 dict(
 num=4, topic=1,
 title="Harden Identity — Entra ID, MFA and Conditional Access",
 objective="Apply Zero Trust to sign-in by enforcing MFA through a Conditional Access policy and troubleshooting a blocked sign-in.",
 desc="Copilot inherits your identity posture, so a weak sign-in is a weak Copilot. In this lab you "
      "put the Zero Trust principle 'verify explicitly' into practice: you review Entra "
      "authentication methods, then build a Conditional Access policy that requires multifactor "
      "authentication for your pilot users. You start it in report-only mode — the professional way "
      "to test a policy without locking anyone out — then enforce it, and finally read the sign-in "
      "logs to troubleshoot exactly why an access attempt was challenged or blocked. " + PROJECT_NOTE,
 build="A Conditional Access policy that enforces MFA for the pilot group, validated first in report-only mode, plus a documented sign-in-log troubleshooting walk-through.",
 services="Microsoft Entra admin center, authentication methods, Conditional Access, sign-in logs, MFA",
 steps=[
   ("Review the authentication methods available to your users. In the Entra admin center open the authentication methods policy and note which methods (Microsoft Authenticator, FIDO2, SMS) are enabled and for whom.",
    "Entra admin center -> Protection -> Authentication methods -> Policies"),
   ("State the Zero Trust intent for this policy in one line in your Runbook before you build anything: which users, which apps, what condition, what control. A policy you cannot state, you cannot troubleshoot.",
    "Intent: For Copilot Pilot users, on all cloud apps, require multifactor authentication on every sign-in."),
   ("Create a Conditional Access policy targeting the pilot group. Assign users = Copilot Pilot, target resources = all cloud apps, and set the grant control to Require multifactor authentication.",
    "Entra admin center -> Protection -> Conditional Access -> Policies -> New policy\nName: CA01 - Require MFA for Copilot Pilot\nUsers: Copilot Pilot\nTarget resources: All cloud apps\nGrant: Require multifactor authentication"),
   ("Turn the policy on in Report-only mode first, not On. Report-only evaluates the policy on real sign-ins and records what WOULD have happened, so you can confirm it before enforcing.",
    "Enable policy: Report-only\nSave"),
   ("Generate sign-ins and inspect the report-only result. Sign in as a pilot user, then open the sign-in logs and read the Report-only tab of that sign-in to confirm the MFA policy would apply.",
    "Entra admin center -> Monitoring & health -> Sign-in logs -> (the sign-in) -> Report-only tab\nExpected: CA01 shows 'Report-only: would apply' with grant = MFA required"),
   ("Enforce the policy. Set CA01 to On, then sign in again as a pilot user and complete the MFA prompt, proving the control now actually challenges the sign-in.",
    "Conditional Access -> CA01 -> Enable policy: On -> Save\nThen sign in as a pilot user: expect an MFA prompt"),
   ("Troubleshoot a blocked or challenged sign-in from the logs — the core Domain 1 skill. Open a sign-in event and read the Conditional Access tab to see exactly which policy applied and why, and the Basic info tab for the failure reason.",
    "Entra admin center -> Sign-in logs -> (a failed/challenged sign-in)\nConditional Access tab: which policies applied and the grant result\nBasic info tab: sign-in error code and failure reason (e.g. MFA required, MFA incomplete)"),
   ("Use the Conditional Access what-if tool to predict policy impact without a real sign-in — the safe way to answer 'what will happen to this user on this app?'.",
    "Entra admin center -> Conditional Access -> What If\nSelect a user, an app and conditions -> Run -> read which policies would apply"),
   ("Record the identity hardening in your Runbook: the policy name and scope, that it was validated in report-only before enforcement, and the troubleshooting path you used to read a sign-in.",
    "Log: Lab 4 — CA01 requires MFA for Copilot Pilot; validated in report-only then enforced; sign-in troubleshooting via Sign-in logs -> Conditional Access tab"),
 ],
 test="You have finished when a pilot user is challenged for MFA by policy CA01, you validated the policy in report-only before enforcing it, and you can open a sign-in log entry and state which Conditional Access policy applied and why the sign-in was challenged or blocked.",
 ),

 dict(
 num=5, topic=1,
 title="Defender XDR, Secure Score, Audit Logs, PIM and App Registrations",
 objective="Read the tenant's threat-protection and identity posture, make admin roles just-in-time with PIM, and inspect how apps and agents are granted permissions.",
 desc="This lab rounds out Domain 1 by touching the tools you use to watch and tighten the tenant. "
      "You open Microsoft Defender XDR to see threat protection correlated in one portal, read the "
      "Identity Secure Score and action one recommendation to raise it, and search the unified "
      "audit log so you can answer 'who did what'. Then you apply least privilege to administration "
      "itself with Privileged Identity Management, and finally inspect app registrations and "
      "enterprise applications — the exact mechanism by which agents will later be granted access "
      "to tenant data. " + PROJECT_NOTE,
 build="An improved Identity Secure Score action, an audit-log search result, an admin role made eligible-not-permanent in PIM, and a documented review of an app's granted permissions.",
 services="Microsoft Defender portal, Identity Secure Score, Microsoft Purview Audit, Entra PIM, app registrations, enterprise applications",
 steps=[
   ("Open the Microsoft Defender portal and get oriented. Look at the Incidents & alerts and the coverage across identity, endpoints, email and cloud apps — this is the single pane for Defender XDR.",
    "Microsoft Defender portal: https://security.microsoft.com\n-> Incidents & alerts -> Incidents"),
   ("Open the Identity Secure Score and read your current percentage and the top recommended actions. This score measures how many recommended identity protections are actually in place.",
    "Microsoft Entra admin center -> Identity Secure Score\n(or Defender portal -> Secure Score for the broader Microsoft Secure Score)"),
   ("Action one recommendation to raise the score — for example confirming that MFA is required for admins (which your Lab 4 policy supports) or that legacy authentication is blocked. Note the score change.",
    "Identity Secure Score -> (an improvement action) -> follow the remediation -> mark/observe status\nExample: 'Require MFA for administrative roles' or 'Block legacy authentication'"),
   ("Search the unified audit log so you can answer accountability questions. In Microsoft Purview open Audit and run a search over the last 24 hours for admin activity, then open one record.",
    "Microsoft Purview portal: https://purview.microsoft.com -> Audit\nDate range: last 24 hours\nActivities: e.g. 'Added member to group' / 'Assigned license'\nRun search -> open a record to see who, what, when"),
   ("Apply least privilege to administration with Privileged Identity Management. Make an admin role eligible rather than permanently active, so it must be activated just-in-time with justification.",
    "Entra admin center -> Identity governance -> Privileged Identity Management -> Microsoft Entra roles -> Roles\nSelect a role (e.g. a scoped admin) -> Add assignments -> Assignment type: Eligible\n(Requires Entra ID P2)"),
   ("Experience just-in-time elevation. As the assigned user, activate the eligible role for a limited time with a justification, and confirm the activation is recorded.",
    "Entra admin center -> PIM -> My roles -> Eligible assignments -> Activate\nSet duration and justification -> Activate"),
   ("Inspect how applications are granted access — the foundation for how agents reach data. Open App registrations and Enterprise applications in Entra and read one app's API permissions, distinguishing delegated (as the user) from application (as itself) permissions.",
    "Entra admin center -> Applications -> App registrations -> (an app) -> API permissions\nEntra admin center -> Applications -> Enterprise applications -> (an app) -> Permissions\nDelegated = acts as the signed-in user; Application = acts as itself, tenant-wide"),
   ("Review who can consent to apps, since over-broad consent is how a rogue app or agent gains data access. Check the user consent settings and note whether admin consent is required.",
    "Entra admin center -> Enterprise applications -> Consent and permissions -> User consent settings\nRecommended: users can consent only to low-risk, verified-publisher permissions; else require admin consent"),
   ("Record the posture in your Runbook: your Secure Score and the action you took, the audit search you can now run, the role you made eligible in PIM, and the app-consent stance for the tenant.",
    "Log: Lab 5 — Secure Score baseline + 1 action; audit search validated; admin role set Eligible in PIM; user app-consent restricted to verified publishers"),
 ],
 test="You have finished when you have raised or confirmed one Identity Secure Score action, returned an admin activity from an audit-log search, made an admin role Eligible in PIM and activated it just-in-time, and can explain the difference between delegated and application permissions for an app or agent.",
 ),
]
