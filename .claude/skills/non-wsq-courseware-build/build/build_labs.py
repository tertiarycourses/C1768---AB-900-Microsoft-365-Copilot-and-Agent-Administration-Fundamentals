#!/usr/bin/env python3
"""Generate labs/labNN-<slug>/README.md for every lab, from the SAME single
source (course_data.py + data_domainN.py) that drives the deck, the Lesson Plan
and the Learner Guide.

This is what keeps the labs 100% aligned with the other three artifacts: the
"## Steps" section is emitted verbatim from each lab's `steps` list, which is
exactly what build_learner_guide.py parses back out of these READMEs. The
surrounding sections (context, what you'll build, verification, troubleshooting,
where this goes next) add the detail a learner needs at the keyboard without
ever introducing a step the deck does not show.
"""
import os, sys, re, importlib, glob

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C


def _load_domains():
    acts = []
    for f in sorted(glob.glob(os.path.join(HERE, "data_domain[0-9]*.py")),
                    key=lambda q: int("".join(c for c in os.path.basename(q) if c.isdigit()) or 0)):
        n = "".join(c for c in os.path.basename(f) if c.isdigit())
        acts += getattr(importlib.import_module(os.path.basename(f)[:-3]), f"DOMAIN{n}", [])
    return acts


ACT = _load_domains()
TOPICS = {t["num"]: t for t in C.TOPICS}


def _find_repo(start):
    env = os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env):
        return env
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")):
            return d
    return os.path.dirname(os.path.dirname(start))


REPO = _find_repo(HERE)
LABS = os.path.join(REPO, "labs")


def slug(title):
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return "-".join(s.split("-")[:6])


# Course-wide troubleshooting — every lab administers the SAME Microsoft 365
# tenant through the admin centers, so the same failure modes recur.
TROUBLE = [
    ("A setting or admin center a colleague can see is missing for me",
     "This is almost always licensing. A feature only appears when the assigned license includes it — Entra ID P2, Defender, premium Purview and Copilot are separate entitlements. Check Billing -> Licenses and the user's assigned services. See Lab 2."),
    ("'You don't have permission' or the blade is greyed out",
     "Your account lacks the required admin role, or the role is eligible-not-active in PIM. Check your roles under Users -> (you) -> Roles, and activate the eligible role in PIM if needed. See Labs 1 and 5."),
    ("A Conditional Access policy locked out a user (or me)",
     "Read the sign-in log Conditional Access tab to see which policy applied, and use the What If tool before enforcing. Always validate in report-only first, and keep a break-glass account excluded. See Lab 4."),
    ("A Purview solution says it is unavailable or unlicensed",
     "Insider Risk, Communication Compliance, DSPM for AI and Data Lifecycle features require premium/E5 compliance licensing. Confirm the license, and confirm you are in the right Purview role group. See Labs 6 and 9."),
    ("A sensitivity label or DLP policy is not taking effect yet",
     "Label and DLP policies can take time to publish and apply across workloads. Confirm the policy is enabled (not just saved), scoped to the right users/locations, and give it time to propagate. See Labs 7 and 8."),
    ("Content Explorer / Activity Explorer shows nothing",
     "Auditing may be off, classification may not have run yet, or your role group lacks the Content Explorer viewer role. Confirm auditing is on and check Roles & scopes. See Lab 6."),
    ("A user can open a file they should not — Copilot would surface it",
     "That is oversharing. Use Manage access on the file and the Data Access Governance reports to find the broad link or 'Everyone except external users' grant, remove it, and re-share to specific people. See Labs 11 and 13."),
    ("Copilot does not appear for a licensed user",
     "Confirm the Microsoft 365 Copilot add-on is actually assigned (not just the base license), that the base license is supported, and allow time for provisioning. Check Users -> (user) -> Licenses and apps. See Lab 14."),
    ("Pay-as-you-go agent consumption is unbounded or unexpected",
     "The billing policy scope is too wide or missing. Confirm the billing policy is linked to an Azure subscription and scoped to specific users/agents, not the whole tenant, and review consumption on a schedule. See Lab 15."),
    ("An agent answers from the wrong content or over-shares",
     "Its knowledge source is too broad. Scope the agent to a specific site/library rather than all of SharePoint, tighten its instructions and refusal rule, and re-test in-scope and out-of-scope questions. See Lab 17."),
    ("An agent went live without review",
     "Enable the agent approval process so agents are reviewed before reaching users, limit who may build agents, and put every agent on the monthly lifecycle review. See Labs 17 and 18."),
]


def prev_next(i):
    out = []
    if i > 0:
        p = ACT[i - 1]
        out.append(f"**Previous:** [Lab {p['num']} — {p['title']}](../lab{p['num']:02d}-{slug(p['title'])}/README.md)")
    if i < len(ACT) - 1:
        n = ACT[i + 1]
        out.append(f"**Next:** [Lab {n['num']} — {n['title']}](../lab{n['num']:02d}-{slug(n['title'])}/README.md)")
    return out


os.makedirs(LABS, exist_ok=True)
written = []
for i, a in enumerate(ACT):
    t = TOPICS[a["topic"]]
    d = os.path.join(LABS, f"lab{a['num']:02d}-{slug(a['title'])}")
    os.makedirs(d, exist_ok=True)

    L = []
    L.append(f"# Lab {a['num']} — {a['title']}")
    L.append("")
    L.append(f"**Course:** {C.TITLE} ({C.COURSE_CODE}) · **Topic {t['code']}:** {t['title']}")
    L.append("")
    L.append("## Objective")
    L.append("")
    L.append(a["objective"])
    L.append("")
    L.append("## Context")
    L.append("")
    L.append(a["desc"])
    L.append("")
    L.append("## What You'll Build")
    L.append("")
    L.append(a["build"])
    L.append("")
    L.append(f"**Tools used:** {a['services']}")
    L.append("")
    L.append("## Before You Start")
    L.append("")
    # Lab 1 is where the tenant is provisioned, so it cannot list the tenant as a
    # prerequisite.
    if a["num"] > 1:
        L.append("- You are signed in to your Microsoft 365 tenant with an administrator account.")
        L.append("- The admin centers listed under Tools used are reachable, and any license the lab needs is assigned.")
        L.append("- Your Copilot Administration Runbook from Lab 1 is open beside you.")
    else:
        L.append("- You can sign up for a Microsoft 365 E5 trial or join the Microsoft 365 Developer Program for a sandbox tenant.")
        L.append("- You will hold a Global Administrator (or equivalently privileged) role in that tenant.")
        L.append("- Optional: the Microsoft Graph PowerShell SDK is installed for the verification steps.")
    L.append("- Your Copilot Administration Runbook document is open, so each setting and its rationale is recorded as you finish.")
    L.append("- You use only a tenant and data you are authorised to administer. No real client personal or "
             "financial data is placed in a sandbox, and admin credentials stay in a password manager — never in a document or prompt.")
    L.append("")
    L.append("## Steps")
    L.append("")
    for n, (instr, cmd) in enumerate(a["steps"], 1):
        L.append(f"{n}. {instr}")
        if cmd:
            L.append("")
            L.append("   ```text")
            for line in cmd.split("\n"):
                L.append(f"   {line}")
            L.append("   ```")
        L.append("")
    L.append("## Verification")
    L.append("")
    L.append("**Test it — you have finished this lab when:**")
    L.append("")
    L.append(a["test"])
    L.append("")
    L.append("## Troubleshooting")
    L.append("")
    L.append("| Symptom | What to do |")
    L.append("|---|---|")
    for sym, fix in TROUBLE:
        L.append(f"| {sym} | {fix} |")
    L.append("")
    L.append("## Where This Goes Next")
    L.append("")
    for line in prev_next(i):
        L.append(f"- {line}")
    L.append("")
    L.append(f"> {getattr(C, 'LAB_NOTE', 'Use only accounts and data you are authorised to use.')}")
    L.append("")

    path = os.path.join(d, "README.md")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    written.append(path)

# labs/README.md index
idx = [f"# {C.TITLE} ({C.COURSE_CODE}) — Hands-On Labs", "",
       f"{len(ACT)} labs across {len(C.TOPICS)} topics. Work through them in order — every lab "
       f"administers the same Microsoft 365 tenant you provision in Lab 1 and hardens it further "
       f"for the labs that follow.", ""]
for t in C.TOPICS:
    idx += [f"## Topic {t['code']} — {t['title']}", ""]
    for a in [x for x in ACT if x["topic"] == t["num"]]:
        idx.append(f"- **[Lab {a['num']} — {a['title']}](lab{a['num']:02d}-{slug(a['title'])}/README.md)** — {a['objective']}")
    idx.append("")
with open(os.path.join(LABS, "README.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(idx))

print(f"Saved {len(written)} lab READMEs + index under {LABS}")
