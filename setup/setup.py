#!/usr/bin/env python3
"""Somali Agent Team — setup (the installer).

One Python file, standard library only, works the same on Windows,
macOS, Linux and Termux. Asks five questions and builds your team
folder (my-team/) around the agent tool YOU already use:

  Codex (ChatGPT)   -> AGENTS.md
  Claude Code       -> CLAUDE.md + .claude/agents/ subagent files
  Antigravity/Gemini-> GEMINI.md
  MausBot / Hermes  -> optional, advanced platforms (config files)

Default roster is Lite — Coordinator, Builder, Reviewer — with memory
ON and the learning loop ON. The full 9-role roster is one answer away.

Interactive, piped, or with flags — all three work:

    python3 setup/setup.py
    printf '1\\n1\\n1\\nAyaan\\nI run a small shop\\n' | python3 setup/setup.py
    python3 setup/setup.py --target codex --lang so --roster full \\
        --name Ayaan --purpose "I run a small shop"

Question order (for piped answers):
  1) tool   2) language   3) roster   4) name   5) purpose
"""
import argparse
import json
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TARGETS = {"1": "codex", "codex": "codex",
           "2": "claude-code", "claude": "claude-code", "claude-code": "claude-code",
           "3": "antigravity", "antigravity": "antigravity", "gemini": "antigravity",
           "4": "mausbot", "mausbot": "mausbot",
           "5": "hermes", "hermes": "hermes"}
PROVIDER_OF = {"codex": "chatgpt", "claude-code": "claude",
               "antigravity": "gemini", "mausbot": None, "hermes": None}
LANGS = {"1": "so", "so": "so", "somali": "so", "soomaali": "so",
         "2": "en", "en": "en", "english": "en"}
ROSTERS = {"1": "lite", "lite": "lite", "2": "full", "full": "full"}

ROLES_ALL = ["coordinator", "builder", "reviewer", "researcher",
             "scribe", "scout", "banker", "guard", "mentor"]
ROLES_LITE = ["coordinator", "builder", "reviewer"]

ROLE_NAMES = {  # slug -> (English name, Somali name)
    "coordinator": ("Coordinator", "Iskuduwe"),
    "builder": ("Builder", "Dhise"),
    "reviewer": ("Reviewer", "Hubiye"),
    "researcher": ("Researcher", "Baare"),
    "scribe": ("Scribe", "Qoraale"),
    "scout": ("Scout", "Raadiye"),
    "banker": ("Banker", "Bangiye"),
    "guard": ("Guard", "Waardiye"),
    "mentor": ("Mentor", "Macallin"),
}
ROLE_DESCRIPTIONS = {  # for Claude Code subagent frontmatter
    "coordinator": "Chief of Staff: the owner's single point of contact. Plans, splits work across the team, tracks state, reports back verdict-first.",
    "builder": "Makes things to spec: code, files, pages, drafts. Works from the Coordinator's hand-off and sends output to the Reviewer.",
    "reviewer": "Quality gate: checks finished work against the task and the facts before anything reaches the owner.",
    "researcher": "Finds facts and verifies them against a second source before the team relies on them.",
    "scribe": "Writes and edits text in the owner's voice: messages, posts, documents, translations.",
    "scout": "Watches for opportunities, changes and risks worth the owner's attention, and reports only what matters.",
    "banker": "Tracks the money picture: income, fixed lines, savings, and whether a purchase truly fits.",
    "guard": "Safety and permissions watchdog: vets outward actions, protects secrets, stops anything unapproved.",
    "mentor": "Macallin, the teacher: teaches the owner to code and to use the team, in Somali or English, at the owner's level.",
}

FIRST_TASK = {
    "en": ("Ask your Coordinator: \"Introduce my team. Read my MEMORY.md back to me, "
           "then write today's first daily log entry.\" It always works, and it proves "
           "memory, roles and reporting in one go."),
    "so": ("Weydii Iskuduwahaaga: \"Kooxdayda i bar. MEMORY.md-gayga ii akhri, "
           "kadibna qor qoraalka maanta ee ugu horreeya ee diiwaanka maalinlaha.\" "
           "Mar walba way shaqaysaa, waxayna hal mar ku caddaynaysaa xusuusta, doorarka iyo warbixinta."),
}

WARNING = (
    "⚠️  WARNING / DIGNIIN: Your memory files hold personal facts about you and\n"
    "    other people. The .gitignore in your team folder keeps memory/ out of\n"
    "    git — never push memory or people files to a public repository.\n"
    "    Faylasha xusuustu waxay hayaan xaqiiqooyin gaar ah oo adiga iyo dad\n"
    "    kaleba ku saabsan. Ha u dirin faylasha xusuusta ama dadka repo dadweyne."
)

TEAM_GITIGNORE = """\
# Somali Agent Team — keep your private memory OUT of git.
# Memory files hold personal facts about you and other people.
# Never push them to a public repository. / Marnaba ha u dirin repo dadweyne.
memory/
*.local
__pycache__/
"""


def ask(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        return ""


def choose(prompt, table, default, given):
    if given:
        return table.get(given.lower(), default)
    return table.get(ask(prompt).lower(), default)


def copy_tree(src, dst):
    if src.exists():
        shutil.copytree(src, dst, dirs_exist_ok=True)


def demote_headers(text):
    """Demote markdown headers one level (for embedding role files)."""
    out = []
    for line in text.splitlines():
        if line.startswith("### "):
            out.append("#" + line)
        elif line.startswith("## "):
            out.append("#" + line)
        elif line.startswith("# "):
            out.append("#" + line)
        else:
            out.append(line)
    return "\n".join(out)


def assemble_agent_file(target, lang, roles, name, purpose):
    """Build the single instruction file the vendor's own agent reads."""
    so = lang == "so"
    fname = {"codex": "AGENTS.md", "claude-code": "CLAUDE.md",
             "antigravity": "GEMINI.md"}[target]
    tool = {"codex": "Codex", "claude-code": "Claude Code",
            "antigravity": "Antigravity / Gemini"}[target]
    if so:
        lines = [f"# Kooxda Wakiillada — {name}",
                 "",
                 f"Faylkani waa maskaxda kooxdaada. {tool} wuu akhriyaa bilowga fadhi kasta.",
                 f"**Milkiile:** {name}  ·  **Ujeeddo:** {purpose}  ·  **Luuqad:** Soomaali",
                 "",
                 "## Sida loo shaqeeyo",
                 "",
                 "1. Bilowga hawl kasta, akhri `memory/MEMORY.md` iyo diiwaanka maanta.",
                 "2. Iskuduwuhu waa meesha kaliya ee milkiiluhu la hadlo; shaqadu waxay marta isaga.",
                 "3. Waxba milkiilaha ha gaarsiin ilaa Hubiyuhu fiiriyo.",
                 "4. Dhammaadka shaqada: go'aannada iyo cashirrada ku qor xusuusta iyo `learning/lessons-learned.md`.",
                 "5. Marnaba ha dirin, ha daabacin, ha kharash garayn, ha tirtirin — oggolaanshaha milkiilaha la'aantiis.",
                 ""]
    else:
        lines = [f"# Agent Team — {name}",
                 "",
                 f"This file is your team's brain. {tool} reads it at the start of every session.",
                 f"**Owner:** {name}  ·  **Purpose:** {purpose}  ·  **Language:** English",
                 "",
                 "## How this team works",
                 "",
                 "1. At the start of any task, read `memory/MEMORY.md` and today's daily log.",
                 "2. The Coordinator is the owner's single point of contact; work flows through it.",
                 "3. Nothing reaches the owner until the Reviewer has checked it.",
                 "4. At the end of work, write decisions and lessons to memory and `learning/lessons-learned.md`.",
                 "5. Never send, post, spend or delete without the owner's explicit approval.",
                 ""]
    for role in roles:
        suffix = ".so.md" if so else ".md"
        body = (ROOT / "agents" / f"{role}{suffix}").read_text(encoding="utf-8")
        lines.append(f"<!-- role: {role} -->")
        lines.append(demote_headers(body).strip())
        lines.append("")
    return fname, "\n".join(lines).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description="Somali Agent Team — setup")
    ap.add_argument("--target", help="codex | claude-code | antigravity | mausbot | hermes")
    ap.add_argument("--lang", help="so | en")
    ap.add_argument("--roster", help="lite | full")
    ap.add_argument("--name")
    ap.add_argument("--purpose")
    ap.add_argument("--out", help="team folder (default: ./my-team)")
    args = ap.parse_args()

    print("=" * 60)
    print("Somali Agent Team — Rakibid / Setup")
    print("Hal qof. Koox dhan. — One person. An entire team.")
    print("=" * 60)

    target = choose(
        "\n1) Qalab kee baad isticmaashaa? / Which tool do you use?\n"
        "   1 = Codex (ChatGPT)   2 = Claude Code   3 = Antigravity / Gemini\n"
        "   4 = MausBot (optional/advanced)   5 = Hermes (optional/advanced)\n   > ",
        TARGETS, "codex", args.target)
    lang = choose(
        "\n2) Luuqaddaada? / Your language?\n"
        "   1 = Soomaali   2 = English\n   > ", LANGS, "so", args.lang)
    so = lang == "so"
    roster_mode = choose(
        "\n3) " + ("Kooxdee? / Which roster?\n"
                   "   1 = Lite (Iskuduwe, Dhise, Hubiye — bilowga ugu fiican)\n"
                   "   2 = Full (dhammaan 9 door)\n   > " if so else
                   "Which roster?\n"
                   "   1 = Lite (Coordinator, Builder, Reviewer — the best start)\n"
                   "   2 = Full (all 9 roles)\n   > "),
        ROSTERS, "lite", args.roster)
    roles = ROLES_LITE if roster_mode == "lite" else ROLES_ALL

    name = args.name or ask("\n4) " + ("Magacaagu? / Your name?\n   > " if so else "Your name?\n   > ")) or "Owner"
    purpose = args.purpose or ask("\n5) " + (
        "Kooxdaadu maxay kuu qaban doontaa? (hal sadar)\n"
        "   What is your team for? (one line)\n   > " if so else
        "What is your team for? (one line)\n   > ")) or ("general help" if not so else "caawimo guud")

    team = Path(args.out) if args.out else Path.cwd() / "my-team"
    if team.exists():
        print(("\nmy-team/ hore ayuu u jiray — faylasha nidaamka waan cusboonaysiinayaa, xusuustaada ma taabanayo."
               if so else "\nmy-team/ already exists — refreshing system files, not touching your memory data."))
    (team / "agents").mkdir(parents=True, exist_ok=True)
    (team / "memory" / "daily").mkdir(parents=True, exist_ok=True)
    (team / "memory" / "people").mkdir(parents=True, exist_ok=True)
    (team / "memory" / "goals").mkdir(parents=True, exist_ok=True)

    # Role files: chosen language, active roster only
    suffix = ".so.md" if so else ".md"
    for role in roles:
        src = ROOT / "agents" / f"{role}{suffix}"
        shutil.copy(src, team / "agents" / src.name)

    # Memory: fill the template with the owner's real answers
    mem = (ROOT / "memory" / "MEMORY.md").read_text(encoding="utf-8")
    mem = mem.replace("[your name]", name)
    mem = mem.replace("[Somali / English]", "Somali" if so else "English")
    mem = mem.replace("[one line — work, business, studies]", purpose)
    (team / "memory" / "MEMORY.md").write_text(mem, encoding="utf-8")
    for tpl, sub in [("daily-log-template.md", "daily"), ("people-template.md", "people"),
                     ("goals-template.md", "goals")]:
        shutil.copy(ROOT / "memory" / tpl, team / "memory" / sub / "TEMPLATE.md")
    shutil.copy(ROOT / "memory" / "MEMORY-GUIDE.md", team / "memory" / "MEMORY-GUIDE.md")

    # Shared trees: learning loop, skills, provider guides, docs, examples,
    # missions and the phone (community) mode.
    for tree in ["learning", "skills", "providers", "docs", "examples",
                 "missions", "community-mode"]:
        copy_tree(ROOT / tree, team / tree)

    # The provider layer: the file the vendor's own agent actually reads.
    provider = PROVIDER_OF[target]
    if target in ("codex", "claude-code", "antigravity"):
        fname, content = assemble_agent_file(target, lang, roles, name, purpose)
        (team / fname).write_text(content, encoding="utf-8")
        if target == "claude-code":
            sub_dir = team / ".claude" / "agents"
            sub_dir.mkdir(parents=True, exist_ok=True)
            for role in roles:
                body = (ROOT / "agents" / f"{role}{suffix}").read_text(encoding="utf-8")
                front = (f"---\nname: {role}\n"
                         f"description: {ROLE_DESCRIPTIONS[role]}\n---\n\n")
                (sub_dir / f"{role}.md").write_text(front + body, encoding="utf-8")
    elif target == "mausbot":
        import re
        cfg = (ROOT / "platforms" / "mausbot" / "team-config.yaml").read_text(encoding="utf-8")
        cfg = cfg.replace('name: "My Team"', f'name: "{name}\'s Team"')
        cfg = cfg.replace('language: "so"', f'language: "{lang}"')
        cfg = cfg.replace('owner: ""', f'owner: "{name}"')
        if so:
            cfg = re.sub(r'(agents/\w+)\.md"', r'\1.so.md"', cfg)
        (team / "team-config.yaml").write_text(cfg, encoding="utf-8")
        shutil.copy(ROOT / "platforms" / "mausbot" / "bridge-protocol.md", team / "bridge-protocol.md")
    elif target == "hermes":
        import re
        cfg = (ROOT / "platforms" / "hermes" / "profiles.yaml").read_text(encoding="utf-8")
        if so:
            cfg = re.sub(r'(agents/\w+)\.md"', r'\1.so.md"', cfg)
        (team / "profiles.yaml").write_text(cfg, encoding="utf-8")
        shutil.copy(ROOT / "platforms" / "hermes" / "gateway-notes.md", team / "gateway-notes.md")

    (team / ".gitignore").write_text(TEAM_GITIGNORE, encoding="utf-8")
    (team / "team.json").write_text(json.dumps({
        "owner": name, "target": target, "provider": provider,
        "language": lang, "purpose": purpose, "mode": roster_mode,
        "roster": roles, "memory": True, "learning_loop": True,
        "created": str(date.today()),
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    role_list = ", ".join(ROLE_NAMES[r][1 if so else 0] for r in roles)
    guide = f"providers/{provider}{'.so' if so else ''}.md" if provider else \
        f"platforms/{target}/SETUP-{target}{'.so' if so else ''}.md"
    if so:
        start = [f"# Bilow halkan — {name}",
                 "",
                 f"Kooxdaadu waa diyaar: {len(roles)} door ({role_list}), xusuus shidan, wareeg barasho shidan.",
                 "",
                 f"1. Ku xir qalabkaaga: fur `{guide}` oo raac tillaabooyinka.",
                 f"2. Hawsha koowaad: {FIRST_TASK['so']}",
                 "3. Hubi caafimaadka: `python3 setup/doctor.py` (repo-ga laga soo rakibay).",
                 "",
                 WARNING]
    else:
        start = [f"# Start here — {name}",
                 "",
                 f"Your team is ready: {len(roles)} roles ({role_list}), memory ON, learning loop ON.",
                 "",
                 f"1. Connect your tool: open `{guide}` and follow the steps.",
                 f"2. First task: {FIRST_TASK['en']}",
                 "3. Health check: `python3 setup/doctor.py` (from the repo you cloned).",
                 "",
                 WARNING]
    (team / "START-HERE.md").write_text("\n".join(start) + "\n", encoding="utf-8")

    print("\n" + "=" * 60)
    if so:
        print(f"Waa dhammaatay, {name}! Kooxdaadu waxay ku jirtaa: {team}/")
        print(f"{len(roles)} door way shaqaynayaan ({role_list}). Xusuustu WAY shidan tahay. Wareegga barashadu WAY shidan yahay.")
        print(f"\nTillaabooyinkaaga xiga:\n")
        print(f"A) Ku xir qalabkaaga — fur {guide} oo raac tillaabooyinka.")
        print(f"B) Hawsha koowaad (mar walba way shaqaysaa): {FIRST_TASK['so']}")
        print("C) Markaad diyaar tahay: missions/ ka dooro hawl, ama docs/FIRST-7-DAYS.so.md raac.")
    else:
        print(f"Done, {name}! Your team is in: {team}/")
        print(f"{len(roles)} roles are active ({role_list}). Memory is ON. The learning loop is ON.")
        print(f"\nYour next steps:\n")
        print(f"A) Connect your tool — open {guide} and follow the steps.")
        print(f"B) First task (it always works): {FIRST_TASK['en']}")
        print("C) When ready: pick a mission from missions/, or follow docs/FIRST-7-DAYS.md.")
    print()
    print(WARNING)
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
