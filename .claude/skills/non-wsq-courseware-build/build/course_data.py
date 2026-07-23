"""
SINGLE SOURCE OF TRUTH — C1768 AB-900 Microsoft 365 Copilot and Agent
Administration Fundamentals.

This is a NON-WSQ commercial short course. It carries NO assessment, NO funding
layer, NO SSG/SkillsFuture/TRAQOM content and NO digital attendance. The course
reference is the plain non-WSQ code C1768 — never a TGS- reference.

ONE TENANT, HARDENED ACROSS THE WHOLE COURSE
--------------------------------------------
Every learner administers ONE Microsoft 365 tenant from Lab 1 to Lab 18. Nothing
here is a throwaway click-through: over four days the learner takes a tenant from
unmanaged to Copilot-ready — hardening identity, governing and labelling data,
closing down oversharing, then licensing, deploying and monitoring Copilot and a
first custom agent — and records every setting in a Copilot Administration
Runbook.

A worked reference scenario (Straits Advisory Group, a Singapore professional-
services firm) is supplied throughout for learners who cannot use a tenant of
their own.

Every artifact (PPT, LP, LG, LG.md, labs/) is generated from this module +
data_domainN.py so they stay 100% aligned.
"""

# ------------------------------------------------------------------ metadata
TITLE        = "AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals"
SHORT_TITLE  = "Microsoft 365 Copilot and Agent Administration (C1768)"  # used in output filenames
COURSE_CODE  = "C1768"                         # non-WSQ code — never a TGS- ref
VERSION      = "v1.0"
VERSION_DATE = "23 July 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 4
# 480 scheduled minutes/day excluding lunch, of which 30 minutes are tea breaks,
# leaving 450 instructional minutes = 7.5 hours/day x 4 days = the advertised 30 hours.
DAY_MINUTES  = 480
HOURS_PER_DAY = 7.5
MODE         = "Instructor-led, hands-on practical labs"

DARK_THEME = False

TRAINER_CERT = (
    "Microsoft 365 and security practitioner experienced in Copilot readiness, "
    "Entra identity, Microsoft Purview data governance and agent administration."
)
TRAINER_DELIVERS = (
    "Professional short courses in Microsoft 365, security, data governance and "
    "AI administration for Tertiary Infotech Academy."
)

# ------------------------------------------------------------------ outcomes
LEARNING_OUTCOMES = [
    "LO1: Navigate the Microsoft 365, Exchange, SharePoint and Teams admin centers, and explain how core objects and license types govern feature access.",
    "LO2: Configure identity and access security with Microsoft Entra ID — authentication methods, MFA, Conditional Access and SSO — and troubleshoot sign-in problems.",
    "LO3: Apply Microsoft Defender XDR threat protection, interpret Identity Secure Score, and use audit logs, Privileged Identity Management and app registrations.",
    "LO4: Govern data for Microsoft 365 and Copilot with Microsoft Purview — sensitivity labels, DLP, retention, Insider Risk Management and Communication Compliance.",
    "LO5: Control how Copilot accesses data via Microsoft Graph, and manage oversharing with DSPM for AI, SharePoint Advanced Management, eDiscovery and data access governance.",
    "LO6: Administer Microsoft 365 Copilot and agents — licensing, feature configuration, adoption analytics, prompt management, agent creation, approval and lifecycle monitoring.",
]
LO_TITLES = [
    "Admin centers & licensing",
    "Identity & access",
    "Threat protection",
    "Purview governance",
    "Copilot data & oversharing",
    "Copilot & agents",
]

# ------------------------------------------------------------------ topics
TOPICS = [
    dict(num=1, code="01",
         title="Microsoft 365 Core Services, Identity and Security",
         subtitle="Admin centers and core objects · Licensing and feature access · SharePoint roles · Zero Trust, Entra ID, MFA and Conditional Access · Defender XDR, Secure Score, audit logs, PIM and app registrations",
         weighting="Domain 1 · 30–35%",
         concepts=[
            ("Microsoft 365 admin centers", "The Microsoft 365, Exchange, SharePoint, Teams and Entra admin centers each own a slice of the tenant; knowing which center owns an object is half of administration."),
            ("Core objects", "Users, groups, licenses, mailboxes, sites and teams are the objects every policy targets — and what Copilot governance ultimately rides on."),
            ("License types and feature access", "A feature only appears if the assigned license includes it; Copilot, Entra ID P2 and premium Purview features each depend on the right base and add-on licenses."),
            ("SharePoint roles and permissions", "Site owners, members and visitors map to permission levels; sharing links and access requests decide who can reach content — and what Copilot can surface."),
            ("Zero Trust", "Verify explicitly, use least-privilege access, assume breach — the three principles that shape every identity and access decision in Microsoft 365."),
            ("Authentication vs authorization", "Authentication proves who you are; authorization decides what you may do. Copilot honours both and never returns content a user is not authorized to open."),
            ("Microsoft Entra ID", "The identity backbone: users, groups, roles and the authentication methods that protect every sign-in to Microsoft 365."),
            ("Multifactor authentication", "A second factor blocks the large majority of identity attacks; authentication methods and registration policy decide how MFA is enforced."),
            ("Conditional Access", "Policies that grant, block or challenge access based on user, device, location and risk — the primary control plane for Zero Trust."),
            ("Single sign-on", "One authenticated identity reaching many applications, reducing password sprawl while centralising control and monitoring."),
            ("Troubleshooting sign-ins", "Sign-in logs, MFA registration state, the Conditional Access what-if tool and risky sign-in signals tell you why an access attempt failed."),
            ("Microsoft Defender XDR", "Correlated threat protection across identity, endpoints, email and cloud apps, investigated from one portal."),
            ("Identity Secure Score", "A measured percentage of recommended identity protections in place, with prioritised actions to raise it."),
            ("Audit logs and Privileged Identity Management", "The unified audit log records who did what; PIM makes admin roles just-in-time and approval-gated instead of standing."),
            ("App registrations and enterprise applications", "How third-party and custom apps — and agents — are granted delegated or application permissions to tenant data."),
         ]),
    dict(num=2, code="02",
         title="Microsoft Purview — Information Protection and Data Loss Prevention",
         subtitle="Purview capabilities · Sensitivity labels and classification · Data Loss Prevention · Insider Risk Management · Communication Compliance · Alerts and least-privilege investigation",
         weighting="Domain 2 · 35–40%",
         concepts=[
            ("Microsoft Purview", "The unified data governance and compliance suite: Information Protection, DLP, Insider Risk Management, Communication Compliance, Data Lifecycle Management and DSPM for AI."),
            ("Data classification", "Sensitive information types, trainable classifiers and exact data match identify what data you hold before you can protect it."),
            ("Sensitivity labels", "Labels that classify and protect content — encryption, watermarks and usage rights — and travel with the file wherever it goes."),
            ("Label policies", "Publishing, default labels, mandatory labelling and auto-labelling decide how labels reach users and content at scale."),
            ("Why labels matter for Copilot", "Copilot honours sensitivity labels: label-enforced encryption and usage rights flow into what Copilot may summarise or generate."),
            ("Data Loss Prevention", "Policies that detect and stop sensitive data leaving through email, Teams, endpoints and the cloud."),
            ("DLP policy design", "Locations, conditions, actions and user overrides — start in test or notify mode before you enforce."),
            ("DLP alerts", "Where matches surface, how to triage them from the alert dashboard, and how to tune false positives."),
            ("Insider Risk Management", "Policies that detect risky user activity — data theft before departure, leaks and policy violations — using pseudonymised signals."),
            ("Communication Compliance", "Detecting inappropriate or non-compliant messages across Teams, Outlook and other channels."),
            ("Compliance boundaries and least privilege", "Purview role groups scope who can see what; an investigator sees only what their role permits."),
            ("Monitoring and alerts", "Every Purview solution raises alerts — a governed tenant reviews and acts on them rather than collecting them."),
         ]),
    dict(num=3, code="03",
         title="Data Governance, Copilot Data Access and Oversharing Control",
         subtitle="Retention and Data Lifecycle Management · How Copilot accesses data via Microsoft Graph · Oversharing and permission control · DSPM for AI · Compliance Manager and Data Explorer · eDiscovery · SharePoint Advanced Management · Data Access Governance",
         weighting="Domain 2 · 35–40%",
         concepts=[
            ("Retention policies", "Rules that keep content for as long as it is needed and delete it when it is not, across Exchange, SharePoint, OneDrive and Teams."),
            ("Data Lifecycle Management", "Retention labels, auto-application and disposition review turn retention from a blunt policy into a per-item lifecycle."),
            ("How Copilot accesses data", "Copilot answers only from content the signed-in user can already access, retrieved through Microsoft Graph and the semantic index."),
            ("Microsoft Graph and the semantic index", "The connective layer Copilot queries; if a user has permission to a file, Copilot can reason over it."),
            ("The oversharing problem", "Broad 'everyone' and 'anyone' permissions that were harmless when nobody searched them become a liability once Copilot can surface them instantly."),
            ("Permission controls against oversharing", "Tightening default sharing, removing broad grants and using site access controls — before Copilot is enabled broadly."),
            ("DSPM for AI", "Data Security Posture Management for AI discovers AI activity, flags risky prompts and sensitive-data exposure, and recommends controls."),
            ("Compliance Manager", "A measured compliance score with improvement actions mapped to regulations and standards."),
            ("Content and Activity Explorer", "Where classified and labelled content lives, and what is happening to it — the evidence base for governance."),
            ("eDiscovery and content search", "Locating, holding and exporting content across the tenant for investigations and legal requests."),
            ("SharePoint Advanced Management", "Reports and controls for oversharing, inactive sites, restricted access and site lifecycle — the toolkit for a Copilot-ready SharePoint."),
            ("Data Access Governance", "SharePoint reports that surface the sites and files most exposed by broad permissions, so you can remediate the worst first."),
            ("Governance before rollout", "Every oversharing control belongs in place before Copilot is switched on broadly, not after users notice what it can find."),
         ]),
    dict(num=4, code="04",
         title="Microsoft 365 Copilot and Agent Administration",
         subtitle="Copilot vs agents · Monthly vs pay-as-you-go licensing · Configurable features · License assignment and billing · Copilot Analytics and adoption · Prompt management · Agent creation, access and approval · Agent monitoring and lifecycle",
         weighting="Domain 3 · 25–30%",
         concepts=[
            ("Built-in Copilot vs agents", "Copilot is the assistant across Microsoft 365 apps; agents are scoped, purpose-built assistants you create for specific tasks and data."),
            ("Copilot capabilities", "Copilot Chat and the app experiences in Word, Excel, PowerPoint, Outlook and Teams, grounded in your organisation's data."),
            ("Configurable features", "Researcher, Analyst and custom agents can be turned on or off; admins decide which capabilities users get."),
            ("Licensing models", "A per-user monthly Copilot licence versus pay-as-you-go metered consumption for agents — each fits a different rollout."),
            ("Assigning Copilot licenses", "Licences are assigned to users directly or by group, and gate who sees Copilot in the apps."),
            ("Billing policies", "Pay-as-you-go requires an Azure subscription and a billing policy that scopes who may incur metered agent cost."),
            ("Copilot Analytics and adoption", "Usage and adoption dashboards show who is using Copilot, how often, and where value is landing."),
            ("Prompt management", "Saving, sharing, scheduling and deleting prompts; curated prompts speed adoption and keep usage on-pattern."),
            ("Configuring user access to agents", "Admin controls decide which users may use, and which may build, agents."),
            ("Creating agents", "Agents are built in Copilot Studio and the agent builder with instructions, knowledge and actions scoped to a task."),
            ("Agent approval", "Agents typically pass through an approval process before they reach users, keeping ungoverned agents out."),
            ("Monitoring agent usage", "Operational insights show agent usage, cost and health so you can manage agents as living services."),
            ("Agent lifecycle management", "Publishing, updating, restricting and retiring agents — an agent is administered, not just created."),
         ]),
]

# ------------------------------------------------------------------ day themes
DAY_THEMES = {
    1: "Microsoft 365 core services, identity and access security",
    2: "Microsoft Purview — information protection and data loss prevention",
    3: "Data governance, Copilot data access and oversharing control",
    4: "Copilot and agent administration — licensing, adoption, agents and lifecycle",
}

# ------------------------------------------------------------------ schedule
# 4 days x 480 scheduled minutes (lunch excluded), of which 30 minutes per day are
# tea breaks — leaving 450 instructional minutes = 7.5 hours/day = 30 hours total.
# No admin/attendance/assessment blocks — this is a non-WSQ commercial course.
def SCHEDULE(lab_titles):
    return {
     1: (DAY_THEMES[1], [
        ("9:00","9:20",20,"admin","Welcome, course introduction, ground rules and learner introductions. Sign in to your Microsoft 365 sandbox tenant and open the Microsoft 365 admin center; each learner confirms the ONE tenant they will harden across the course"),
        ("9:20","10:35",75,"topic","TOPIC 01 (Part 1) — Core services and the admin centers: the Microsoft 365, Exchange, SharePoint, Teams and Entra admin centers and the objects each owns; users, groups, licenses, mailboxes, sites and teams; how license types decide feature accessibility; SharePoint site roles, permission levels and sharing; the Zero Trust principles and the difference between authentication and authorization"),
        ("10:35","10:50",15,"break","Tea break"),
        ("10:50","12:30",100,"lab","Hands-on: "+lab_titles([1,2])),
        ("12:30","13:30",60,"lunch","Lunch break"),
        ("13:30","14:50",80,"topic","TOPIC 01 (Part 2) — Identity, access and threat protection: Microsoft Entra ID users, groups and roles; authentication methods and MFA; Conditional Access as the Zero Trust control plane; single sign-on; troubleshooting sign-ins with sign-in logs, MFA state and risky sign-ins; Microsoft Defender XDR; Identity Secure Score; the unified audit log; Privileged Identity Management; app registrations and enterprise applications"),
        ("14:50","15:05",15,"break","Tea break"),
        ("15:05","17:45",160,"lab","Hands-on: "+lab_titles([3,4,5])),
        ("17:45","18:00",15,"recap","Day 1 recap — your hardened identity foundation — and Q&A"),
     ]),
     2: (DAY_THEMES[2], [
        ("9:00","9:15",15,"recap","Day 1 recap and check-in on each learner's tenant"),
        ("9:15","10:40",85,"topic","TOPIC 02 (Part 1) — Microsoft Purview and information protection: the Purview solutions and the compliance portal; data classification with sensitive information types and trainable classifiers; sensitivity labels and what they enforce; label policies, default and mandatory labelling and auto-labelling; why Copilot honours sensitivity labels"),
        ("10:40","10:55",15,"break","Tea break"),
        ("10:55","12:30",95,"lab","Hands-on: "+lab_titles([6,7])),
        ("12:30","13:30",60,"lunch","Lunch break"),
        ("13:30","14:55",85,"topic","TOPIC 02 (Part 2) — Data Loss Prevention and risk: DLP policies across email, Teams, endpoints and cloud; policy locations, conditions, actions and user overrides; test versus enforce; the DLP alert dashboard and tuning false positives; Insider Risk Management policies and pseudonymised signals; Communication Compliance; Purview role groups and least-privilege investigation"),
        ("14:55","15:10",15,"break","Tea break"),
        ("15:10","17:45",155,"lab","Hands-on: "+lab_titles([8,9])),
        ("17:45","18:00",15,"recap","Day 2 recap — your governed, labelled data estate — and Q&A"),
     ]),
     3: (DAY_THEMES[3], [
        ("9:00","9:15",15,"recap","Day 2 recap and check-in on each learner's tenant"),
        ("9:15","10:40",85,"topic","TOPIC 03 (Part 1) — Retention and how Copilot sees data: retention policies across Exchange, SharePoint, OneDrive and Teams; Data Lifecycle Management, retention labels and disposition review; how Copilot retrieves only what the user can already access through Microsoft Graph and the semantic index; why decade-old broad permissions become an oversharing liability the moment Copilot can surface them"),
        ("10:40","10:55",15,"break","Tea break"),
        ("10:55","12:30",95,"lab","Hands-on: "+lab_titles([10,11])),
        ("12:30","13:30",60,"lunch","Lunch break"),
        ("13:30","14:55",85,"topic","TOPIC 03 (Part 2) — Controlling oversharing: DSPM for AI to discover AI activity and sensitive-data exposure; Compliance Manager and its improvement actions; Content Explorer and Activity Explorer; eDiscovery content search; SharePoint Advanced Management reports and controls; Data Access Governance reports; sequencing every oversharing control before a broad Copilot rollout"),
        ("14:55","15:10",15,"break","Tea break"),
        ("15:10","17:45",155,"lab","Hands-on: "+lab_titles([12,13])),
        ("17:45","18:00",15,"recap","Day 3 recap — a Copilot-ready, oversharing-controlled SharePoint — and Q&A"),
     ]),
     4: (DAY_THEMES[4], [
        ("9:00","9:20",20,"recap","Day 3 recap and check-in on each learner's tenant before the Copilot rollout"),
        ("9:20","10:35",75,"topic","TOPIC 04 (Part 1) — Copilot licensing and configuration: built-in Copilot versus purpose-built agents; the Copilot experiences across Word, Excel, PowerPoint, Outlook and Teams; configurable features including Researcher and Analyst; monthly per-user licensing versus pay-as-you-go metered agents; assigning Copilot licences by user and group; billing policies for pay-as-you-go"),
        ("10:35","10:50",15,"break","Tea break"),
        ("10:50","12:30",100,"lab","Hands-on: "+lab_titles([14,15])),
        ("12:30","13:30",60,"lunch","Lunch break"),
        ("13:30","14:50",80,"topic","TOPIC 04 (Part 2) — Adoption, agents and lifecycle: Copilot Analytics and adoption dashboards; prompt management — saving, sharing, scheduling and deleting prompts; configuring which users may use and build agents; creating an agent with instructions, knowledge and actions; the agent approval process; monitoring agent usage, cost and operational insights; publishing, updating, restricting and retiring agents"),
        ("14:50","15:05",15,"break","Tea break"),
        ("15:05","17:45",160,"lab","Hands-on: "+lab_titles([16,17,18])),
        ("17:45","18:00",15,"recap","Course wrap-up — your Copilot Administration Runbook, the staged rollout plan and next steps — and Q&A"),
     ]),
    }

# ------------------------------------------------------------------ deck content
COURSE_OVERVIEW = dict(
    section_title="Course Fundamentals",
    concepts_title="What This Course Is About",
    concepts=[
        ("Administer, don't just use", "This course is about running Copilot safely for an organisation: the admin centers, identity, data governance and controls behind a rollout."),
        ("Secure the ground first", "Copilot inherits your tenant's identity and permissions, so you harden identity and govern data before you switch it on broadly."),
        ("Govern the data Copilot sees", "Sensitivity labels, DLP, retention and oversharing controls decide what Copilot can surface — get them right and Copilot is safe by design."),
        ("Run Copilot and agents as services", "Licensing, adoption analytics, agent approval and lifecycle monitoring keep Copilot governed after go-live, not just at launch."),
    ],
    framework_title="The Four Parts",
    framework=[
        ("Core Services & Security", "Admin centers, licensing, identity, Entra, Conditional Access and Defender XDR."),
        ("Information Protection", "Purview sensitivity labels, DLP, Insider Risk and Communication Compliance."),
        ("Data Governance", "Retention, Copilot data access, oversharing control, DSPM for AI and eDiscovery."),
        ("Copilot & Agents", "Licensing, adoption, prompt management, agent creation, approval and lifecycle."),
    ],
    statement=dict(
        headline="Copilot is only as safe as the tenant underneath it.",
        body="Copilot answers from whatever a user can already reach. Half of Copilot administration is therefore identity and data governance — tightening permissions, labelling sensitive data and controlling oversharing — long before the first licence is assigned.",
        kicker="THE GOVERNING PRINCIPLE",
    ),
    pillars_title="What You'll Practise",
    pillars=[
        ("A secured Microsoft 365 tenant", ["Admin centers mapped", "Entra MFA and Conditional Access", "Defender XDR and Secure Score"]),
        ("A governed data estate", ["Sensitivity labels and DLP", "Retention and lifecycle", "Insider Risk and Communication Compliance"]),
        ("A Copilot-ready SharePoint", ["Oversharing reports", "Data Access Governance", "DSPM for AI"]),
        ("A managed Copilot and agents", ["Licensing and billing", "Adoption analytics", "Agent creation, approval and lifecycle"]),
    ],
    arc_title="How Every Lab Progresses",
    arc=[
        "The trainer demonstrates the control in the live admin center on the shared scenario.",
        "You configure it in your own Microsoft 365 sandbox tenant, not a throwaway example.",
        "You verify the result against the lab's explicit success test, in the portal or in PowerShell.",
        "You record the setting and its rationale in your Copilot Administration Runbook.",
        "You carry the tenant forward — each lab hardens the same tenant for the next.",
    ],
)

# ------------------------------------------------------------------ LG content
LG_INTRO = (
    "This Learner Guide accompanies the AB-900 Microsoft 365 Copilot and Agent Administration "
    "Fundamentals (C1768) course. It carries the full detail of all 18 hands-on labs, in the "
    "order you will run them, together with the concepts each lab depends on."
)
LG_INTRO2 = (
    "The course is built around one running scenario — a firm making its Microsoft 365 tenant "
    "safe for Copilot — that you administer from the first lab to the last. Wherever possible use "
    "a Microsoft 365 sandbox tenant of your own; a worked reference scenario is supplied for "
    "anyone who cannot."
)
LG_SETUP = dict(
    needs=[
        "A laptop (Windows or Mac) with a modern browser and a stable internet connection.",
        "A Microsoft 365 tenant you can administer — ideally a free Microsoft 365 E5 trial or a Microsoft 365 Developer Program sandbox with sample data.",
        "A Global Administrator (or equivalently privileged) account in that tenant, used only for this course.",
        "Microsoft 365 E5 or the equivalent trials, so Entra ID P2, Defender XDR and the premium Purview solutions are available to explore.",
        "A Microsoft 365 Copilot trial or licence if available; where it is not, the Copilot and agent labs are completed as guided configuration-and-document walkthroughs in the admin center and the Copilot Studio trial.",
        "Optional but recommended: the Microsoft Graph PowerShell SDK, for the verification steps.",
    ],
    verify_text="Confirm you can sign in to the Microsoft 365 admin center as an administrator and, optionally, connect with Microsoft Graph PowerShell before Day 1 — every lab configures this same tenant.",
    verify_code="Install-Module Microsoft.Graph -Scope CurrentUser\nConnect-MgGraph -Scopes \"User.Read.All\",\"Directory.Read.All\"\nGet-MgOrganization | Format-List DisplayName, Id",
    conventions=[
        "Placeholders such as <YOUR_TENANT>, <YOUR_ADMIN_UPN> and <PILOT_GROUP> are replaced with your own values.",
        "Every lab ends with a 'Test it' step — an explicit check in the portal or in PowerShell before you move on.",
        "Each lab adds a dated entry to your Copilot Administration Runbook, so you finish with a complete configuration record.",
    ],
)
LAB_NOTE = (
    "Use only a tenant and data you are authorised to administer. Never place real client personal "
    "or financial data in a sandbox, and keep administrator credentials in a password manager — "
    "never in a document, a screenshot or a prompt."
)
LG_WRAPUP = dict(
    title="Wrap-Up",
    intro="Across four days you have taken a Microsoft 365 tenant from unmanaged to Copilot-ready — hardened identity, governed and labelled data, closed oversharing, then licensed, deployed and monitored Copilot and a first agent.",
    sections=[
        dict(title="What you configured", bullets=[
            "A mapped set of admin centers and a licensing model that grants the right features.",
            "Entra identity protection — MFA, Conditional Access and just-in-time admin with PIM.",
            "Defender XDR threat protection and a measured, improved Identity Secure Score.",
            "Purview information protection — sensitivity labels, DLP, retention, Insider Risk Management and Communication Compliance.",
            "Oversharing brought under control with DSPM for AI, SharePoint Advanced Management and Data Access Governance.",
            "Copilot licensed and deployed, adoption measured, and a first agent created, approved and monitored.",
        ]),
        dict(title="What to do next", bullets=[
            "Run the oversharing and Data Access Governance reports monthly and remediate the worst sites first.",
            "Expand Copilot from the pilot group in staged rings, reviewing adoption and DLP alerts at each ring.",
            "Review Identity Secure Score and Compliance Manager scores each month and action the top recommendations.",
            "Govern every new agent through the same approval and lifecycle process before it reaches users.",
        ]),
    ],
)
LG_NEXT_STEPS = [
    "Apply the same hardening sequence — identity, then data, then oversharing, then Copilot — to your production tenant.",
    "Keep sensitivity labels and DLP policies current as new client data types appear.",
    "Review Copilot adoption analytics and prompt libraries each month and coach low-adoption teams.",
    "Put every new agent through approval, monitor its usage and cost, and retire agents that are no longer used.",
]
LG_GLOSSARY = [
    ("Admin center", "A web portal for administering one part of Microsoft 365 — Microsoft 365, Exchange, SharePoint, Teams, Entra, Defender or Purview."),
    ("Agent", "A scoped, purpose-built Copilot assistant created with instructions, knowledge and actions for a specific task."),
    ("App registration", "A record in Microsoft Entra ID that lets an application or agent authenticate and request delegated or application permissions."),
    ("Communication Compliance", "A Microsoft Purview solution that detects inappropriate or non-compliant messages across Teams, Outlook and other channels."),
    ("Compliance Manager", "A Microsoft Purview tool that gives a measured compliance score with improvement actions mapped to regulations."),
    ("Conditional Access", "An Entra policy engine that grants, blocks or challenges access based on user, device, location and risk."),
    ("Content Explorer", "A Purview view of where classified and labelled content lives across the tenant."),
    ("Copilot", "Microsoft 365 Copilot — the AI assistant across Microsoft 365 apps, grounded in your organisation's data."),
    ("Copilot Studio", "The low-code environment for building, publishing and managing custom agents."),
    ("Data Access Governance", "SharePoint reports that surface the sites and files most exposed by broad permissions."),
    ("Data Lifecycle Management", "The Purview solution for retaining and deleting content with retention labels, policies and disposition review."),
    ("DLP", "Data Loss Prevention — policies that detect and stop sensitive data leaving through email, Teams, endpoints and the cloud."),
    ("DSPM for AI", "Data Security Posture Management for AI — discovers AI activity and sensitive-data exposure and recommends controls."),
    ("eDiscovery", "Locating, holding, searching and exporting content across the tenant for investigations and legal requests."),
    ("Enterprise application", "The instance of an app in your tenant to which users are assigned and permissions are consented."),
    ("Identity Secure Score", "A measured percentage of recommended identity protections in place, with prioritised actions to improve it."),
    ("Insider Risk Management", "A Purview solution that detects risky user activity using pseudonymised signals."),
    ("License", "An assignment that grants a user a set of Microsoft 365 services and features, including Copilot."),
    ("Microsoft Defender XDR", "Correlated threat protection across identity, endpoints, email and cloud apps in one portal."),
    ("Microsoft Entra ID", "Microsoft's cloud identity service — users, groups, roles, authentication and Conditional Access."),
    ("Microsoft Graph", "The API layer through which Copilot retrieves the content a signed-in user is permitted to access."),
    ("Microsoft Purview", "The unified data governance and compliance suite spanning protection, DLP, retention and risk."),
    ("MFA", "Multifactor authentication — requiring a second factor beyond a password to sign in."),
    ("Oversharing", "Content shared far more broadly than intended, which Copilot can surface instantly once enabled."),
    ("PIM", "Privileged Identity Management — just-in-time, approval-gated activation of administrator roles."),
    ("Retention policy", "A rule that keeps content for as long as it is needed and deletes it when it is not."),
    ("Semantic index", "The index over your organisation's content that Copilot queries within a user's permissions."),
    ("Sensitivity label", "A Purview label that classifies and protects content with encryption, marking and usage rights."),
    ("SharePoint Advanced Management", "Reports and controls for oversharing, inactive sites, restricted access and site lifecycle."),
    ("Single sign-on", "One authenticated identity reaching many applications without signing in again to each."),
    ("Zero Trust", "The security model of verify explicitly, use least-privilege access and assume breach."),
]

# ------------------------------------------------------------------ version history
VERSION_HISTORY = [
    ("1.0", VERSION_DATE, "Initial release — C1768 AB-900 Microsoft 365 Copilot and Agent Administration Fundamentals courseware.", TRAINER),
]
