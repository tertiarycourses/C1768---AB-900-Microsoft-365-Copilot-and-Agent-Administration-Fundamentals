"""
Domain 2 (part 1) — Microsoft Purview: Information Protection and Data Loss
Prevention (Topic 02). Labs 6-9.

These labs govern the DATA before Copilot ever sees it. You classify and label
sensitive content, stop it leaking with DLP, and stand up Insider Risk and
Communication Compliance — all in the SAME tenant you hardened in Domain 1, and
all recorded in the same Copilot Administration Runbook.
"""

PROJECT_NOTE = (
    "RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot "
    "Administration Runbook and relied on by the labs that follow."
)

DOMAIN2 = [
 dict(
 num=6, topic=2,
 title="Tour Microsoft Purview and Classify Your Data",
 objective="Navigate the Microsoft Purview solutions and use data classification to discover what sensitive data the tenant holds.",
 desc="You cannot protect data you have not identified, so information protection starts with "
      "classification. In this lab you get oriented in the Microsoft Purview portal — the home of "
      "Information Protection, DLP, Insider Risk, Communication Compliance, Data Lifecycle "
      "Management and DSPM for AI — then use the built-in sensitive information types and trainable "
      "classifiers to see what confidential content already lives in your tenant. This inventory is "
      "the evidence base for the labels and DLP policies you build next. " + PROJECT_NOTE,
 build="An orientation map of the Purview solutions, a run of Content Explorer showing classified content, and a shortlist of the sensitive information types that matter to your organisation.",
 services="Microsoft Purview portal, data classification, sensitive information types, trainable classifiers, Content Explorer",
 steps=[
   ("Open the Microsoft Purview portal and list the solutions available to you. Confirm you can see Information Protection, Data Loss Prevention, Data Lifecycle Management, Insider Risk Management, Communication Compliance and DSPM for AI (availability depends on your licensing).",
    "Microsoft Purview portal: https://purview.microsoft.com\n-> Solutions (left navigation)"),
   ("Turn on auditing if it is not already on, because most Purview solutions depend on it. Confirm the unified audit log is recording.",
    "Microsoft Purview portal -> Audit -> confirm 'Auditing is on' (enable if prompted)"),
   ("Explore the built-in sensitive information types (SITs) — the patterns Purview uses to recognise things like credit-card, NRIC/FIN and passport numbers. Find two or three relevant to your scenario.",
    "Purview -> Information Protection -> Classifiers -> Sensitive info types\nExamples for the scenario: 'Credit Card Number', 'Singapore NRIC', financial account patterns"),
   ("Look at trainable classifiers, which recognise categories of content by example rather than by pattern (contracts, financial statements, source code). Note which built-in classifiers you could use.",
    "Purview -> Information Protection -> Classifiers -> Trainable classifiers"),
   ("Run Content Explorer to see where classified content already sits across SharePoint, OneDrive and Exchange. Filter by a sensitive information type and open the list of matching locations.",
    "Purview -> Information Protection -> Explorers -> Content explorer\nFilter by a sensitive info type -> review matching files and locations\n(Access requires the Content Explorer role groups.)"),
   ("Draw up your organisation's shortlist of sensitive data. In your Runbook, list the three or four data types that most need protection and label enforcement in your tenant.",
    "Sensitive data shortlist (scenario): client financial statements, engagement contracts, personal data (NRIC), pricing/rate cards"),
   ("Confirm classification role access, since Content Explorer and the classifiers are gated by Purview role groups. Note who in the org would hold the Information Protection roles.",
    "Purview -> Settings/Roles & scopes -> Role groups\nRelevant: Information Protection, Content Explorer Content Viewer / List Viewer"),
   ("Record the classification baseline in your Runbook: which solutions you can access, that auditing is on, the SITs and classifiers you will rely on, and your sensitive-data shortlist.",
    "Log: Lab 6 — Purview solutions mapped; auditing confirmed on; sensitive-data shortlist defined; Content Explorer reviewed"),
 ],
 test="You have finished when auditing is confirmed on, you have run Content Explorer against at least one sensitive information type and seen matching locations, and your Runbook lists the sensitive data types your labels and DLP will target.",
 ),

 dict(
 num=7, topic=2,
 title="Create and Publish Sensitivity Labels",
 objective="Build a sensitivity label scheme that classifies and protects content, and publish it so it reaches users and Copilot honours it.",
 desc="Sensitivity labels are the core of information protection and the control Copilot most "
      "directly respects: a label can encrypt a file and restrict its usage rights, and Copilot "
      "honours those rights when it decides what it may summarise or generate. In this lab you "
      "design a small, clear label taxonomy, configure protection on the most sensitive label, "
      "publish the labels to your pilot users through a label policy, and apply a label to prove "
      "the protection travels with the file. " + PROJECT_NOTE,
 build="A published set of sensitivity labels (including one that encrypts and restricts access), a label policy scoped to the pilot group, and a labelled, protected test document.",
 services="Microsoft Purview Information Protection, sensitivity labels, label policies, encryption and usage rights",
 steps=[
   ("Design a small taxonomy first — too many labels kill adoption. Write a three- or four-tier scheme in your Runbook before you build anything.",
    "Taxonomy: Public | General | Confidential | Highly Confidential\n(Highly Confidential = client financial data, encrypted and access-restricted.)"),
   ("Create the labels. In Purview Information Protection, create each label with a clear name and description, defining scope as items (files and emails).",
    "Purview -> Information Protection -> Labels -> Create a label\nName each label; scope = Items (Files & emails)"),
   ("Add protection to the top label. On 'Highly Confidential', configure encryption and assign usage rights so only defined users/groups can open and use the content.",
    "Highly Confidential -> Protection settings -> Encrypt\nAssign permissions: Copilot Pilot -> Co-Author (or Viewer)\nOptionally: content marking (watermark/header 'HIGHLY CONFIDENTIAL')"),
   ("Add visual marking to a middle label so classification is visible without encryption. On 'Confidential', add a header or footer.",
    "Confidential -> Content marking -> Footer: 'Confidential — Straits Advisory Group'"),
   ("Publish the labels with a label policy scoped to your pilot group, and set sensible policy behaviour so labelling actually happens.",
    "Purview -> Information Protection -> Label policies -> Publish labels\nLabels: the four above\nUsers/groups: Copilot Pilot\nPolicy settings: default label = General; require a justification to lower a label; (optionally) require a label on items"),
   ("Apply a label as a user to prove it works. In Word/Excel online or desktop as a pilot user, apply 'Highly Confidential' to a test document and confirm the encryption/marking is applied.",
    "Open a test document as a pilot user -> Sensitivity -> Highly Confidential\nExpected: marking appears; the file is now encrypted with the assigned rights"),
   ("Test that protection travels with the file. As a user who is NOT granted rights on the label, try to open the labelled document and confirm access is denied.", ""),
   ("Connect the label to Copilot in one line in your Runbook: because Copilot honours label rights, content a user cannot open under the label is content Copilot will not surface to them.",
    "Note: Copilot respects sensitivity-label encryption and usage rights, so labels directly bound Copilot's output."),
   ("Record the label scheme in your Runbook: the taxonomy, which label encrypts and who it grants rights to, the policy scope, and the default/justification settings.",
    "Log: Lab 7 — sensitivity labels published to pilot; Highly Confidential encrypts and restricts to Copilot Pilot; default label General; justification required to downgrade"),
 ],
 test="You have finished when your labels are published to the pilot group, a pilot user can apply 'Highly Confidential' to a document and see it encrypted, a user without rights is denied access to that document, and your Runbook explains how the label constrains what Copilot can surface.",
 ),

 dict(
 num=8, topic=2,
 title="Data Loss Prevention Policies and Alerts",
 objective="Create a DLP policy that detects and stops sensitive data from leaving, validate it in test mode, then enforce it and triage its alerts.",
 desc="Labels classify data; Data Loss Prevention keeps it from walking out the door. In this lab "
      "you build a DLP policy that watches for your organisation's sensitive information across "
      "Exchange, SharePoint, OneDrive and Teams, and blocks or warns when someone tries to share "
      "it externally. As with Conditional Access, you start in test mode with policy tips before "
      "you enforce, so you learn the impact without disrupting users. Then you trigger a match and "
      "triage it from the DLP alert dashboard. " + PROJECT_NOTE,
 build="A DLP policy protecting a sensitive information type, first run in simulation/test mode then enforced, plus a triaged DLP alert.",
 services="Microsoft Purview Data Loss Prevention, DLP policy locations, conditions and actions, policy tips, DLP alerts",
 steps=[
   ("State the DLP intent in one line before building — what data, which locations, what action — so the policy is testable.",
    "Intent: If content contains a Highly Confidential label OR a credit-card/NRIC number, block sharing it with people outside the organisation, and alert."),
   ("Create the DLP policy from a template or custom, and choose the locations to protect. Include Exchange, SharePoint, OneDrive and Teams for tenant-wide coverage.",
    "Purview -> Data Loss Prevention -> Policies -> Create policy\nTemplate: Custom (or a financial/privacy template)\nLocations: Exchange email, SharePoint sites, OneDrive accounts, Teams chat and channel messages"),
   ("Define the rule conditions. Match on your sensitive information type and/or the 'Highly Confidential' sensitivity label, so the policy protects both pattern-detected and labelled content.",
    "Rule -> Conditions:\n  Content contains: Sensitive info types -> (your SITs)\n  OR Content contains: Sensitivity labels -> Highly Confidential"),
   ("Set the actions and user experience. Restrict access / block sharing with people outside the organisation, show a policy tip, and allow an override with business justification where appropriate.",
    "Actions: Restrict access or block sharing to people outside your organization\nUser notifications: on (policy tip)\nUser overrides: allow with justification (optional) or block outright for the top tier\nIncident reports/alerts: on"),
   ("Turn the policy on in test mode with policy tips, not enforced. This shows users the tip and logs matches without actually blocking, so you can measure impact.",
    "Policy mode: Test it out first (turn on policy tips)\nSave"),
   ("Trigger a match. As a pilot user, try to share a document containing the sensitive data (or the Highly Confidential label) with an external address, and observe the policy tip in test mode.", ""),
   ("Review the match in the DLP alerts dashboard and open the alert to see the matched content, the rule that fired, and the user action.",
    "Purview -> Data Loss Prevention -> Alerts -> open the alert\nRead: policy/rule matched, sensitive info detected, user, action taken"),
   ("Enforce the policy once the test looks right. Switch the mode to On (enforce), then repeat the external-share attempt and confirm it is now blocked.",
    "Policy -> Edit -> Mode: On (enforce the policy) -> Save\nRetry external share: expect it to be blocked with the policy tip"),
   ("Tune one false positive to practise reducing noise — for example narrowing a condition or raising the instance count so ordinary content stops matching.",
    "Rule -> Conditions -> adjust instance count / add exceptions -> Save"),
   ("Record the DLP posture in your Runbook: the policy scope, the conditions, that it was validated in test mode before enforcement, and where its alerts are triaged.",
    "Log: Lab 8 — DLP policy blocks external sharing of Highly Confidential/SIT content across Exchange/SPO/OneDrive/Teams; tested then enforced; alerts triaged in Purview DLP Alerts"),
 ],
 test="You have finished when your DLP policy shows a policy tip in test mode, an external share of protected content is blocked once enforced, and you have opened a DLP alert and read which rule fired, on what content and what action was taken.",
 ),

 dict(
 num=9, topic=2,
 title="Insider Risk Management and Communication Compliance",
 objective="Stand up an Insider Risk Management policy and a Communication Compliance policy, and review their alerts within least-privilege boundaries.",
 desc="Some data risk comes not from outside attackers but from insiders — a departing employee "
      "taking client files, or inappropriate messages that create compliance exposure. In this lab "
      "you configure two Purview solutions that address this: Insider Risk Management, which uses "
      "pseudonymised signals to detect risky activity like data exfiltration, and Communication "
      "Compliance, which detects non-compliant messages across Teams and Outlook. You also see how "
      "Purview role groups keep investigators to least privilege, so monitoring never becomes "
      "surveillance. " + PROJECT_NOTE,
 build="An Insider Risk policy (e.g. data theft by departing users), a Communication Compliance policy, and a documented review of their alerts under scoped roles.",
 services="Microsoft Purview Insider Risk Management, Communication Compliance, role groups, pseudonymisation, alerts",
 steps=[
   ("Confirm prerequisites and roles. Insider Risk and Communication Compliance are premium solutions; confirm your licensing, and note that they use dedicated role groups so only authorised investigators see cases.",
    "Purview -> Insider Risk Management (requires premium/E5 compliance)\nRole groups: Insider Risk Management (Analysts/Investigators); Communication Compliance"),
   ("Set Insider Risk settings, including privacy. Turn on the settings and confirm pseudonymisation of usernames, so analysts see risk before identity — the privacy-by-design default.",
    "Purview -> Insider Risk Management -> Settings\nPrivacy: 'Show anonymized versions of usernames' (pseudonymisation) = on\nEnable the analytics/indicators you need"),
   ("Create an Insider Risk policy from a template that fits the scenario — for example detecting potential data theft by departing users, which links to HR-signalled leavers.",
    "Insider Risk Management -> Policies -> Create policy\nTemplate: 'Data theft by departing users' (or 'Data leaks')\nSelect users/groups in scope and the indicators (e.g. downloads, USB copy, external share)"),
   ("Review how Insider Risk surfaces work. Open Alerts and, if any exist, an example case, noting the triage flow: alert -> case -> investigation, all under pseudonymised identities until escalation.",
    "Insider Risk Management -> Alerts / Cases\n(Alerts populate as scoped activity occurs; review the triage flow.)"),
   ("Create a Communication Compliance policy to detect non-compliant messages. Use a template (offensive language, or sensitive information in messages) scoped to reviewers.",
    "Purview -> Communication Compliance -> Policies -> Create policy\nTemplate: 'Detect inappropriate text' or 'Monitor for sensitive info'\nScope: users/groups; Reviewers: a named reviewer\nChannels: Teams, Exchange"),
   ("Review Communication Compliance alerts and the reviewer actions available (resolve, escalate, notify), noting that reviewers only see what their policy scopes.",
    "Communication Compliance -> Policies -> (policy) -> Pending / alerts\nReviewer actions: Resolve, Escalate, Tag, Notify"),
   ("Verify least privilege with role groups. Confirm that a user not in the Insider Risk or Communication Compliance role groups cannot open those cases — the compliance boundary that keeps monitoring lawful.",
    "Purview -> Roles & scopes -> Role groups\nConfirm only members of the relevant role group can access cases/alerts"),
   ("Record the risk posture in your Runbook: the Insider Risk policy and that identities are pseudonymised, the Communication Compliance policy and its reviewer, and the role groups that scope access.",
    "Log: Lab 9 — Insider Risk 'departing users' policy live with pseudonymisation on; Communication Compliance policy with named reviewer; access limited to scoped role groups"),
 ],
 test="You have finished when an Insider Risk policy and a Communication Compliance policy both exist and are scoped to the right users and reviewers, pseudonymisation is on for Insider Risk, and you can explain how role groups keep an unauthorised user out of the cases.",
 ),
]
