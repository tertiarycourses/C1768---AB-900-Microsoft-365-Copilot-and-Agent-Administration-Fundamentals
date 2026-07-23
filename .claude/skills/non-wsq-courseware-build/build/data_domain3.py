"""
Domain 2 (part 2) — Data Governance, Copilot Data Access and Oversharing Control
(Topic 03). Labs 10-13.

This is where the course turns directly to Copilot. You set retention and
lifecycle, see exactly how Copilot reaches data through Microsoft Graph, then
find and close the oversharing that would otherwise let Copilot surface content to
the wrong people — using DSPM for AI, SharePoint Advanced Management, eDiscovery
and Data Access Governance. Same tenant, same Runbook.
"""

PROJECT_NOTE = (
    "RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot "
    "Administration Runbook and relied on by the labs that follow."
)

DOMAIN3 = [
 dict(
 num=10, topic=3,
 title="Retention Policies and Data Lifecycle Management",
 objective="Configure retention so content is kept as long as it is needed and deleted when it is not, using both policies and retention labels.",
 desc="Governance is not only about protecting data — it is also about not keeping it forever. "
      "Retention reduces the surface Copilot can reach: content that has been disposed of cannot be "
      "surfaced. In this lab you create a retention policy across the main workloads, then a "
      "retention label with disposition review for a specific record type, and publish it. You see "
      "how Data Lifecycle Management turns a blunt keep-everything approach into a per-item "
      "lifecycle with defensible deletion. " + PROJECT_NOTE,
 build="A retention policy spanning Exchange, SharePoint, OneDrive and Teams, plus a published retention label with disposition review for a records category.",
 services="Microsoft Purview Data Lifecycle Management, retention policies, retention labels, disposition review",
 steps=[
   ("Decide the retention intent before configuring, in one line per data type, so the policy is defensible.",
    "Intent: keep client engagement records 7 years then dispose with review; keep Teams chat 1 year then delete."),
   ("Create a retention policy across workloads. In Data Lifecycle Management, create a policy that retains content for a set period across Exchange, SharePoint, OneDrive and Teams.",
    "Purview -> Data Lifecycle Management -> Policies -> Retention policies -> New\nLocations: Exchange mailboxes, SharePoint sites, OneDrive accounts, Teams channel/chat\nRetain for: e.g. 1 year, then (retain and delete / delete)"),
   ("Create a retention label for a specific record type that needs a longer, reviewed lifecycle — for example client engagement records kept seven years.",
    "Purview -> Data Lifecycle Management -> Labels -> Create a label\nRetention: retain 7 years from when labelled/created\nAt end of period: Trigger a disposition review"),
   ("Add a disposition reviewer so deletion is a decision, not an accident. Assign a reviewer to the label's disposition stage.",
    "Retention label -> Disposition review -> add reviewer(s)\n(Reviewers act at the Records Management / Disposition surface.)"),
   ("Publish the retention label so users and sites can apply it. Publish it to the Client Engagements site and the pilot users.",
    "Purview -> Data Lifecycle Management -> Label policies -> Publish labels\nLabels: the 7-year engagement-records label\nLocations: Client Engagements site; Copilot Pilot users"),
   ("Apply the label to a document as a user and confirm the retention now governs that item.",
    "Client Engagements site -> a document -> Retention/Apply label -> engagement-records label"),
   ("Explain the Copilot link in your Runbook: retention shrinks what exists to be surfaced, and disposition review means sensitive records are removed on a schedule rather than lingering where Copilot could reach them.",
    "Note: disposed content cannot be surfaced by Copilot; retention is part of reducing Copilot's data surface."),
   ("Record the lifecycle in your Runbook: the retention policy scope and period, the retention label and its disposition review, and where the label is published.",
    "Log: Lab 10 — retention policy across all four workloads; 7-year engagement-records label with disposition review published to Client Engagements"),
 ],
 test="You have finished when a retention policy applies across Exchange, SharePoint, OneDrive and Teams, a retention label with disposition review is published and applied to a document, and you can explain how retention and disposition reduce the data surface Copilot can reach.",
 ),

 dict(
 num=11, topic=3,
 title="How Copilot Accesses Data — Graph, Permissions and the Oversharing Risk",
 objective="Trace how Copilot retrieves data through Microsoft Graph within user permissions, and demonstrate the oversharing risk on a real site.",
 desc="This is the conceptual keystone of the whole course made concrete. Copilot never has its own "
      "god-mode access — it retrieves content through Microsoft Graph and the semantic index, "
      "strictly within what the signed-in user is already permitted to open. That sounds safe, and "
      "it is exactly why oversharing is dangerous: if a user can technically open a file because of "
      "a forgotten 'everyone' permission, Copilot will happily find and summarise it. In this lab "
      "you prove the mechanism, then manufacture and detect an oversharing case. " + PROJECT_NOTE,
 build="A demonstrated permission-trimming behaviour (a user only gets what they can access), plus an identified oversharing case on a SharePoint site and its remediation.",
 services="Microsoft Graph, SharePoint permissions, sharing links, site access, semantic index (conceptual)",
 steps=[
   ("Establish the principle in your Runbook in one line: Copilot answers only from content the signed-in user can already access, retrieved via Microsoft Graph and the semantic index — it is permission-trimmed.",
    "Principle: Copilot = user's own access, retrieved through Graph. It never bypasses permissions."),
   ("Create the oversharing hazard deliberately, on a test site, so you can see and then fix it. On a test document library, add a 'People in your organisation' link or grant the 'Everyone except external users' claim.",
    "Client Engagements (or a test site) -> a sensitive document -> Share -> 'People in <org>' link\n(or Site permissions -> add 'Everyone except external users' to a library)"),
   ("Show the consequence with two accounts. As a pilot user who should NOT have business access, confirm you can nonetheless open the file because of the broad link — this is precisely what Copilot would surface.", ""),
   ("Locate the broad grant. Use the site's permissions and the 'Manage access' pane on the file to see exactly who has access and via which link or group.",
    "File -> Manage access -> Links / Direct access\nSite -> Settings -> Site permissions -> Advanced permissions settings"),
   ("Remediate by least privilege. Remove the org-wide link (or the 'Everyone except external users' grant) and re-share to only the specific people who need it.",
    "File -> Manage access -> remove the broad link/grant\nRe-share: 'Specific people' -> the intended users only"),
   ("Re-test that the unauthorised user can no longer open the file, proving the remediation closed the path Copilot would have used.", ""),
   ("Note the pre-Copilot rule in your Runbook: broad grants that were harmless when nobody searched become high-impact the instant Copilot is enabled, so oversharing must be closed BEFORE broad rollout.",
    "Rule: close oversharing before enabling Copilot broadly; a 'harmless' org-wide link becomes a data-exposure the moment Copilot can find it."),
   ("Record the case in your Runbook: how you reproduced oversharing, how you detected it, and the least-privilege remediation you applied.",
    "Log: Lab 11 — demonstrated Copilot's permission-trimmed access; reproduced and remediated an org-wide-link oversharing case on Client Engagements"),
 ],
 test="You have finished when you can show that a broad sharing link let an unintended user open a file, you removed the broad grant and re-shared to specific people, the unintended user is now denied, and your Runbook states why oversharing must be closed before Copilot rollout.",
 ),

 dict(
 num=12, topic=3,
 title="DSPM for AI, Compliance Manager and Data Explorer",
 objective="Use DSPM for AI to discover AI-related data risk, read Compliance Manager for improvement actions, and use the Explorers as your governance evidence base.",
 desc="With permissions understood, you now turn on the tooling that watches AI-specific data risk "
      "and measures your overall posture. Data Security Posture Management for AI discovers where AI "
      "(including Copilot) is touching sensitive data and flags risky prompts and exposure. "
      "Compliance Manager scores your compliance and hands you prioritised improvement actions. "
      "Content Explorer and Activity Explorer are your evidence base — where classified content is, "
      "and what is happening to it. Together they tell you whether the tenant is genuinely "
      "Copilot-ready. " + PROJECT_NOTE,
 build="A DSPM for AI review with at least one recommendation noted, a Compliance Manager improvement action identified, and an Activity Explorer review of label activity.",
 services="Microsoft Purview DSPM for AI, Compliance Manager, Content Explorer, Activity Explorer",
 steps=[
   ("Open DSPM for AI and run the initial discovery. Review the recommendations it surfaces about AI data risk and Copilot readiness.",
    "Purview -> DSPM for AI (Data Security Posture Management for AI)\n-> Overview / Recommendations -> review and enable recommended policies"),
   ("Turn on a DSPM for AI recommended policy — for example detecting sensitive info in AI prompts and responses, or a one-click policy set for securing Copilot.",
    "DSPM for AI -> Recommendations -> (e.g.) 'Detect risky interactions in AI apps' / 'Protect sensitive data referenced in Copilot' -> enable"),
   ("Review AI activity reports to see how DSPM for AI reports prompts and responses interacting with sensitive data across Copilot and other AI apps.",
    "DSPM for AI -> Reports / Activity explorer -> filter to AI activity"),
   ("Open Compliance Manager and read your compliance score and the assessment it maps to. Note that the score is driven by concrete improvement actions.",
    "Purview -> Compliance Manager -> Overview (compliance score)"),
   ("Pick one improvement action, read what it requires, and note its point value and status. Link it back to something you already did (e.g. MFA, DLP) or plan to do.",
    "Compliance Manager -> Improvement actions -> (select one) -> read implementation and testing guidance"),
   ("Use Activity Explorer to see what is happening to labelled content — label applied, changed, downgraded, or a DLP rule matched. This is your ongoing evidence of governance in action.",
    "Purview -> Information Protection -> Explorers -> Activity explorer\nFilter: activity type = 'Label applied' / 'Label changed' / 'DLP rule matched'"),
   ("Confirm Content Explorer still reflects your labelling from Lab 7, closing the loop between classify, label and monitor.",
    "Purview -> Information Protection -> Explorers -> Content explorer -> filter by sensitivity label"),
   ("Record the posture in your Runbook: the DSPM for AI recommendation you enabled, your Compliance Manager score and the action you chose, and that Activity Explorer confirms labelling is happening.",
    "Log: Lab 12 — DSPM for AI discovery run + 1 policy enabled; Compliance Manager score noted + 1 improvement action; Activity Explorer confirms label activity"),
 ],
 test="You have finished when DSPM for AI has run its discovery and you have enabled at least one of its recommendations, you have identified a specific Compliance Manager improvement action with its point value, and Activity Explorer shows real label activity in your tenant.",
 ),

 dict(
 num=13, topic=3,
 title="eDiscovery, SharePoint Advanced Management and Data Access Governance",
 objective="Run an eDiscovery content search, and use SharePoint Advanced Management and Data Access Governance to find and remediate the tenant's worst oversharing.",
 desc="This lab closes Domain 2 with the heavy machinery for finding data and finding exposure at "
      "scale. You run an eDiscovery content search to locate content across the tenant — the same "
      "capability used for investigations and legal holds. Then you use SharePoint Advanced "
      "Management and the Data Access Governance reports to surface the sites and files most exposed "
      "by broad permissions, and remediate the worst, so that when Copilot is switched on in Domain "
      "3 it has nothing it should not find. " + PROJECT_NOTE,
 build="An eDiscovery content search with results, a Data Access Governance report reviewed, and a remediation applied to the most over-permissioned site (e.g. restricted access or a policy).",
 services="Microsoft Purview eDiscovery, content search, SharePoint Advanced Management, Data Access Governance reports, Restricted Access Control",
 steps=[
   ("Run an eDiscovery content search to locate content across the tenant. Create a search with keywords or a sensitive info type across SharePoint, OneDrive and Exchange, and review the statistics.",
    "Purview -> eDiscovery -> (Standard) -> Cases -> create case -> Searches -> New search\nConditions: keywords / sensitive info type\nLocations: SharePoint + OneDrive + Exchange -> run -> review statistics"),
   ("Note what eDiscovery adds beyond search: the ability to place a hold and export results for an investigation or legal request, under scoped eDiscovery roles.",
    "eDiscovery case -> Holds (preserve content) ; Export (package results)\nRoles: eDiscovery Manager / Reviewer"),
   ("Open SharePoint Advanced Management capabilities. Review the oversharing and governance reports it provides (requires the SharePoint Advanced Management license).",
    "SharePoint admin center -> Reports / Data access governance\n(SharePoint Advanced Management adds oversharing reports, restricted access control, inactive site policies)"),
   ("Run a Data Access Governance report to find the most exposed sites — those with 'Everyone except external users' links or the widest sharing.",
    "SharePoint admin center -> Reports -> Data access governance\nReports: 'Sharing links' (Anyone / People in org) ; 'Sensitivity labels' ; 'Permissioned users'\nSort to find the worst-exposed sites"),
   ("Pick the worst-exposed site and remediate it. Apply a control such as Restricted Access Control (limit the site to a defined group) or remove the broad links surfaced by the report.",
    "SharePoint admin center -> Active sites -> (worst site) -> Settings\nApply: Restricted Access Control policy (allow only a specified group)\nor remediate the broad links from the DAG report"),
   ("Apply an inactive-site or site-lifecycle policy to reduce future exposure from abandoned sites that accumulate stale, over-permissioned content.",
    "SharePoint admin center -> Policies -> Site lifecycle management / Inactive site policy -> configure"),
   ("Re-run the Data Access Governance report (or note it will refresh) to confirm the remediated site is no longer among the worst-exposed, closing the loop.",
    "SharePoint admin center -> Reports -> Data access governance -> confirm the remediated site's exposure has dropped"),
   ("Record the oversharing programme in your Runbook: the eDiscovery search you can run, the DAG reports you use, the site you remediated and how, and the lifecycle policy you set.",
    "Log: Lab 13 — eDiscovery content search run; DAG reports reviewed; worst site remediated with Restricted Access Control; inactive-site policy set. Tenant now Copilot-ready."),
 ],
 test="You have finished when an eDiscovery content search returns results across workloads, a Data Access Governance report has surfaced your most over-permissioned sites, and you have remediated at least one of them with a restricted-access control or by removing broad links — completing the tenant's Copilot readiness.",
 ),
]
