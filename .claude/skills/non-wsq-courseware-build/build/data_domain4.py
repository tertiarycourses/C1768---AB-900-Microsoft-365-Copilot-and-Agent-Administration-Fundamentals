"""
Domain 3 — Microsoft 365 Copilot and Agent Administration (Topic 04). Labs 14-18.

The tenant is now hardened and governed, so this is where Copilot is actually
switched on and administered: licensing and billing, deployment to the pilot,
adoption analytics and prompt management, then creating, approving, monitoring and
governing the lifecycle of a first agent. Same tenant, same Copilot Administration
Runbook — which by the end is a complete rollout record.

Where a live Microsoft 365 Copilot licence is not available in the sandbox, the
Copilot-dependent steps are completed as guided configuration-and-document
walkthroughs in the admin center and the Copilot Studio trial; the administrative
surfaces are the same either way.
"""

PROJECT_NOTE = (
    "RUNBOOK BUILDING BLOCK — the configuration you make in this lab is recorded in your Copilot "
    "Administration Runbook and relied on by the labs that follow."
)

DOMAIN4 = [
 dict(
 num=14, topic=4,
 title="Copilot vs Agents, Licensing Models and Assigning Licenses",
 objective="Distinguish built-in Copilot from agents, compare the licensing models, and assign Copilot licenses to your pilot group.",
 desc="Now that the tenant is safe, you decide how Copilot is paid for and who gets it. First you "
      "pin down the difference between built-in Copilot — the assistant across the Microsoft 365 "
      "apps — and agents, the scoped assistants you build for specific tasks. Then you compare the "
      "two commercial models: a per-user monthly Copilot licence versus pay-as-you-go metered "
      "consumption for agents. Finally you assign Copilot licences to your pilot group, reusing the "
      "group-based licensing you set up in Lab 2. " + PROJECT_NOTE,
 build="A documented Copilot-vs-agents and monthly-vs-PAYG decision, and Microsoft 365 Copilot licences assigned to the pilot group (or the assignment walked through where licences are unavailable).",
 services="Microsoft 365 admin center (Copilot, Billing, Licenses), group-based licensing, Copilot licensing models",
 steps=[
   ("Write the Copilot-vs-agents distinction in your Runbook so the rest of the day is grounded.",
    "Built-in Copilot: assistant across Word/Excel/PowerPoint/Outlook/Teams + Copilot Chat, per-user licensed.\nAgents: scoped, purpose-built assistants you create (Copilot Studio / agent builder), often pay-as-you-go."),
   ("Compare the two licensing models and record when each fits.",
    "Monthly per-user Microsoft 365 Copilot: predictable cost for broad daily use in the apps.\nPay-as-you-go (metered): agents/consumption billed to an Azure subscription; fits variable or pilot agent use."),
   ("Open the Copilot admin surface in the Microsoft 365 admin center and review the tenant's Copilot status, settings and available licences.",
    "Microsoft 365 admin center -> Copilot -> Overview / Settings\nMicrosoft 365 admin center -> Billing -> Licenses -> Microsoft 365 Copilot"),
   ("Confirm prerequisites for Copilot. Note the base licensing Copilot requires and that your Domain 1-2 hardening (identity, labels, DLP, oversharing) is the real prerequisite for a safe rollout.",
    "Prereqs: supported Microsoft 365 base license + Microsoft 365 Copilot add-on; Entra ID; and (best practice) the governance you built in Labs 3-13."),
   ("Assign Microsoft 365 Copilot licences to the pilot group using group-based licensing, so entitlement follows membership. If no Copilot licences exist, walk through the assignment surface and document the exact steps.",
    "Microsoft 365 admin center -> Teams & groups -> Copilot Pilot -> Licenses (or Entra -> Groups -> Copilot Pilot -> Licenses)\nAssign: Microsoft 365 Copilot"),
   ("Verify the assignment. Confirm a pilot user shows the Copilot licence, and (if live) that Copilot now appears in their apps.",
    "Microsoft 365 admin center -> Users -> Active users -> (pilot user) -> Licenses and apps -> Microsoft 365 Copilot = on\nPowerShell: Get-MgUserLicenseDetail -UserId <pilot-user> | ? {$_.SkuPartNumber -like '*COPILOT*'}"),
   ("Decide the rollout ring. Confirm the pilot group is the first ring and document the criteria to expand to the next ring (adoption, no DLP incidents, oversharing clean).",
    "Rollout rings: Ring 0 = Copilot Pilot -> Ring 1 = a business unit -> Org-wide, gated on adoption + clean DLP/oversharing."),
   ("Record the licensing decision in your Runbook: the Copilot-vs-agents and monthly-vs-PAYG choices, the licences assigned to the pilot group, and the ring plan.",
    "Log: Lab 14 — Copilot licensing model chosen; Copilot add-on assigned to Copilot Pilot via group-based licensing; staged ring plan documented"),
 ],
 test="You have finished when your Runbook clearly distinguishes built-in Copilot from agents and monthly from pay-as-you-go licensing, Microsoft 365 Copilot is assigned to the pilot group (or the assignment path is documented step-by-step), and you can verify a pilot user's Copilot entitlement.",
 ),

 dict(
 num=15, topic=4,
 title="Configure Copilot Features and Manage Billing Policies",
 objective="Configure which Copilot features users get, and set up a pay-as-you-go billing policy for metered agent consumption.",
 desc="With licences assigned, you now decide what Copilot actually does in your tenant and how "
      "metered usage is paid for. You review the configurable Copilot features — capabilities such "
      "as Researcher and Analyst, web search grounding, and which agents users may access — and set "
      "them to match your governance stance. Then you set up the commercial plumbing for "
      "pay-as-you-go: linking an Azure subscription and creating a billing policy that scopes who "
      "may incur metered agent cost, so consumption never runs unbounded. " + PROJECT_NOTE,
 build="A configured Copilot feature set (e.g. Researcher/Analyst and web-search grounding decisions) and a pay-as-you-go billing policy scoping metered consumption to defined users.",
 services="Microsoft 365 admin center (Copilot settings), Copilot feature controls, Azure subscription, pay-as-you-go billing policy",
 steps=[
   ("Review the configurable Copilot features in the admin center and record which you will enable for the pilot.",
    "Microsoft 365 admin center -> Copilot -> Settings\nExamples: Copilot web search grounding on/off; access to specific agents; Researcher and Analyst availability"),
   ("Decide and set web-search grounding. Choose whether Copilot may ground answers on the web for the pilot, aligning with your data-governance posture, and apply the setting.",
    "Copilot -> Settings -> Web search (Bing) grounding -> set per your policy\n(Off = answers only from tenant + model; On = also public web.)"),
   ("Decide availability of the built-in reasoning agents (Researcher and Analyst) for the pilot, and note the rationale.",
    "Copilot -> Settings / Agents -> Researcher, Analyst -> enable for pilot (or hold) with a documented reason"),
   ("Turn to billing for agents. Confirm an Azure subscription is available (or create a trial/pay-as-you-go subscription) to receive metered consumption charges.",
    "Azure portal -> Subscriptions -> confirm/create a subscription for metered Copilot/agent consumption"),
   ("Create a pay-as-you-go billing policy that scopes who can incur metered cost, so only intended users/agents consume against the subscription.",
    "Microsoft 365 admin center -> Copilot -> Billing / Setup -> create billing policy\nLink the Azure subscription; scope the policy to Copilot Pilot (and/or specific agents)"),
   ("Confirm the scope. Verify the billing policy applies to the pilot group and not the whole tenant, so consumption is bounded during the pilot.",
    "Copilot -> Billing -> (policy) -> Assigned to: Copilot Pilot -> confirm scope"),
   ("Document a cost guardrail. Note where you would monitor consumption and what threshold would trigger review, so metered agent use cannot surprise finance.",
    "Guardrail: review metered consumption weekly during pilot; investigate if it exceeds the agreed pilot budget."),
   ("Record the configuration in your Runbook: the Copilot features enabled/disabled and why, the Azure subscription linked, and the billing policy scope and guardrail.",
    "Log: Lab 15 — Copilot features configured for pilot (web grounding, Researcher/Analyst decisions); PAYG billing policy linked to Azure and scoped to Copilot Pilot with a weekly cost review"),
 ],
 test="You have finished when Copilot feature settings are configured deliberately for the pilot with documented reasons, a pay-as-you-go billing policy is linked to an Azure subscription and scoped to the pilot group (not the whole tenant), and your Runbook records a consumption guardrail.",
 ),

 dict(
 num=16, topic=4,
 title="Copilot Analytics, Adoption and Prompt Management",
 objective="Measure Copilot usage and adoption, and manage the prompt library that keeps usage effective and on-pattern.",
 desc="A rollout you cannot measure is a rollout you cannot defend, so this lab is about visibility "
      "and enablement. You open Copilot Analytics and the adoption dashboards to see who is using "
      "Copilot, how often and where value is landing, and you learn to read the signals that tell "
      "you a ring is ready to expand. Then you manage prompts — saving, sharing, scheduling and "
      "deleting them — because a curated prompt library is the fastest way to lift adoption and keep "
      "people using Copilot well. " + PROJECT_NOTE,
 build="A read of the Copilot adoption dashboard with the key metrics noted, and a managed prompt library (a shared prompt created, and the save/share/schedule/delete controls understood).",
 services="Copilot Analytics, Viva Insights adoption dashboard, Microsoft 365 admin center usage reports, prompt gallery and management",
 steps=[
   ("Open the Copilot usage and adoption reporting in the admin center and note the headline metrics: enabled users, active users and usage by app.",
    "Microsoft 365 admin center -> Reports -> Usage -> Microsoft 365 Copilot\n(also Copilot -> Overview for adoption at a glance)"),
   ("Open the richer Copilot Analytics / Viva adoption dashboard if available, and identify the metrics that indicate real adoption versus mere licence assignment.",
    "Copilot Analytics (Viva Insights) -> adoption dashboard\nRead: active users trend, actions taken, per-app usage, retention"),
   ("Define your ring-expansion signal from these metrics, and record it, so expansion is data-driven not calendar-driven.",
    "Expansion signal: e.g. >=70% of Ring 0 active weekly for 3 weeks AND zero unresolved DLP incidents -> expand to Ring 1."),
   ("Turn to prompts. Open the prompt gallery and review how prompts are provided and discovered by users.",
    "Microsoft 365 Copilot -> prompt gallery (in Copilot Chat / admin-curated prompts)"),
   ("Create and share a prompt for the pilot. Save a useful, scenario-relevant prompt and share it so pilot users can find and reuse it.",
    "Copilot Chat -> a good prompt -> Save\nShare the saved prompt with Copilot Pilot (or submit for the admin-curated gallery)\nExample: 'Summarise this client engagement letter and list the deliverables and deadlines.'"),
   ("Practise the full prompt lifecycle: save, share, schedule (where supported) and delete, so you can curate the library over time.",
    "Prompt controls: Save -> Share -> Schedule (if available) -> Delete\nRemove low-quality or outdated prompts so the library stays trustworthy."),
   ("Tie adoption to governance in one line: rising adoption must be watched alongside DLP and oversharing signals, not celebrated on its own.",
    "Note: review adoption together with DLP alerts and Data Access Governance each cycle."),
   ("Record the adoption and prompt approach in your Runbook: the metrics you track, your expansion signal, and the curated prompt(s) you shared.",
    "Log: Lab 16 — Copilot adoption metrics tracked; data-driven ring-expansion signal defined; curated prompt created and shared to Copilot Pilot"),
 ],
 test="You have finished when you can read the Copilot adoption metrics for your tenant and state a data-driven signal for expanding the rollout, and you have created and shared at least one curated prompt and can describe the save/share/schedule/delete lifecycle.",
 ),

 dict(
 num=17, topic=4,
 title="Create an Agent, Configure Access and Run It Through Approval",
 objective="Build a scoped agent with instructions, knowledge and actions, configure who may use it, and take it through the approval process.",
 desc="This is the build lab of Domain 3. You create a first custom agent for a real task from the "
      "scenario — for example an agent that answers questions from the firm's approved engagement "
      "templates and policies — giving it clear instructions, a scoped knowledge source, and only "
      "the actions it needs. Crucially, you scope who may use it and run it through the approval "
      "process, because an ungoverned agent that anyone can build and publish is exactly the risk "
      "this course exists to prevent. " + PROJECT_NOTE,
 build="A working, scoped agent (instructions + grounded knowledge + least-privilege actions), user-access configured to the pilot group, and the agent submitted through the approval process.",
 services="Copilot Studio / agent builder, agent instructions and knowledge, actions, user access controls, agent approval workflow",
 steps=[
   ("Confirm who is allowed to build agents. In the admin controls, check that agent creation is limited to authorised users (not everyone), matching least privilege.",
    "Microsoft 365 admin center -> Copilot -> Settings/Agents -> who can create/build agents\nCopilot Studio admin controls -> environment and maker permissions"),
   ("Define the agent's job in one line before building — scope is what keeps an agent reliable and safe.",
    "Agent purpose: 'Engagement Assistant — answers staff questions using only the firm's approved engagement templates and policy library.'"),
   ("Create the agent in Copilot Studio / the agent builder, and give it clear instructions (role, what it may and may not do, tone, and a refusal rule for out-of-scope questions).",
    "Copilot Studio -> Create -> New agent (or Copilot -> agent builder)\nInstructions: role = engagement assistant; answer only from provided knowledge; if unknown, say so and point to the policy owner."),
   ("Add a scoped knowledge source — a specific SharePoint site or document library — NOT the whole tenant, so the agent grounds only on approved content.",
    "Agent -> Knowledge -> add source\nScope: the 'Client Engagements' policy library (a specific site/library), not 'all of SharePoint'."),
   ("Add only the actions the agent needs, if any, and avoid write or high-privilege actions for a first agent. Prefer read-only grounding.",
    "Agent -> Actions -> add only what is required (ideally none/read-only for v1)\nAvoid actions that send mail or modify records in a first agent."),
   ("Test the agent in the maker canvas. Ask an in-scope question and confirm a grounded answer, then an out-of-scope question and confirm it refuses or defers.",
    "Copilot Studio -> Test\nIn-scope: 'What are the standard deliverables in our audit engagement letter?' -> grounded answer\nOut-of-scope: 'What is the CEO's salary?' -> refusal/defer"),
   ("Configure user access so only the pilot group can use the agent, keeping the blast radius small.",
    "Agent -> Share / Access -> add Copilot Pilot only (not the whole organisation)"),
   ("Submit the agent through the approval process before it goes to users, so an admin reviews and approves it. Note who the approver is and what they check.",
    "Publish/Submit for admin approval\nMicrosoft 365 admin center -> Copilot -> Agents -> Pending approval -> (approver reviews scope, knowledge, actions, access) -> Approve\n(Enable agent submission/approval in Copilot settings if not already on.)"),
   ("Record the agent in your Runbook: its purpose and scope, its knowledge source and actions, who may use it, and that it passed approval.",
    "Log: Lab 17 — 'Engagement Assistant' agent built with scoped knowledge, read-only, shared to Copilot Pilot only, and approved via the agent approval process"),
 ],
 test="You have finished when your agent answers an in-scope question from its scoped knowledge and refuses an out-of-scope one, access is limited to the pilot group, and the agent has been taken through the approval process rather than published ungoverned.",
 ),

 dict(
 num=18, topic=4,
 title="Monitor Agent Usage, Operational Insights and Lifecycle",
 objective="Monitor an agent's usage, cost and health, and manage its full lifecycle — update, restrict and retire — so agents stay governed after launch.",
 desc="An agent is a service, not a one-off build, so this final lab is about running it responsibly "
      "for the long term. You open the operational insights for your agent to see its usage, cost "
      "and health, and decide what 'healthy' looks like. Then you walk the rest of the lifecycle: "
      "publishing an update, restricting or disabling an agent that misbehaves, and retiring one "
      "that is no longer needed. You close the course by assembling your Copilot Administration "
      "Runbook into a rollout pack. " + PROJECT_NOTE,
 build="An agent-monitoring review (usage, cost, health), a practised lifecycle action (update and restrict/retire), and a completed Copilot Administration Runbook assembled into a rollout pack.",
 services="Copilot/agent operational insights, usage and cost monitoring, agent lifecycle (publish, update, restrict, retire), Copilot Administration Runbook",
 steps=[
   ("Open the operational insights for agents and read your agent's usage — sessions, active users and top questions — so you know whether it is actually used.",
    "Microsoft 365 admin center -> Copilot -> Agents -> (your agent) -> Insights / Usage\n(or Copilot Studio -> Analytics for the agent)"),
   ("Review agent cost against the pay-as-you-go billing policy from Lab 15, confirming metered consumption is within the pilot guardrail.",
    "Copilot -> Billing / consumption reports -> filter to the agent\nCompare against the weekly guardrail set in Lab 15."),
   ("Assess agent health and quality. Review unanswered or deflected questions and any error signals, and note one improvement to the agent's instructions or knowledge.",
    "Agent analytics -> unresolved/deflected questions, satisfaction, errors\nImprovement: e.g. add a missing policy doc to knowledge, or tighten the refusal instruction."),
   ("Publish an update. Make the improvement to instructions or knowledge and re-publish, showing that updates are versioned and go through the same controls.",
    "Copilot Studio -> edit the agent -> Publish (new version)\nConfirm the update reaches only the scoped Copilot Pilot users."),
   ("Practise restricting an agent. Disable or restrict access to the agent as you would if it misbehaved, then re-enable it — the control you need for incident response.",
    "Agent -> Access/Settings -> disable or restrict to a smaller group -> confirm users lose access -> re-enable"),
   ("Practise retiring an agent. Walk through removing/retiring an agent that is no longer needed, so ungoverned, forgotten agents do not accumulate.",
    "Microsoft 365 admin center -> Copilot -> Agents -> (an agent) -> Remove/Retire\nDocument: owner sign-off, knowledge handling, and communication before retirement."),
   ("Define the ongoing agent governance cadence in your Runbook, so every agent is reviewed on a schedule rather than left to drift.",
    "Cadence: monthly agent review — usage, cost, health, access still appropriate, retire if unused for N months."),
   ("Assemble the rollout pack. Consolidate your Copilot Administration Runbook: tenant/identity hardening, data governance, oversharing remediation, Copilot licensing and configuration, adoption, and the agent's build/approval/monitoring record.",
    "Runbook contents: Labs 1-5 identity+security; 6-9 information protection; 10-13 governance+oversharing; 14-16 Copilot licensing+adoption; 17-18 agent build+lifecycle."),
   ("Record the close-out in your Runbook: the agent's monitoring baseline, the lifecycle actions you practised, the governance cadence, and that the rollout pack is complete.",
    "Log: Lab 18 — agent usage/cost/health reviewed; update published; restrict and retire practised; monthly agent-governance cadence set; Copilot Administration Runbook assembled as the rollout pack"),
 ],
 test="You have finished when you can read your agent's usage, cost and health, you have published an update and practised restricting and retiring an agent, you have set a recurring agent-governance cadence, and your Copilot Administration Runbook is assembled as a complete rollout pack covering all four days.",
 ),
]
