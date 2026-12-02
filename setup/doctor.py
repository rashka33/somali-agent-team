#!/usr/bin/env python3
"""Somali Agent Team — doctor / dhaqtarka.

A health check for a team folder built by setup.py. Run it after setup,
and any time the team "stops working." Every check prints PASS or FAIL;
every FAIL prints the exact fix, in English and Somali.

    python3 setup/doctor.py              # checks ./my-team
    python3 setup/doctor.py my-team      # checks a folder you name

Exit code 0 = local setup passed, 1 = something needs fixing.
Does not check sign-in or run an AI mission.
Standard library only.
"""
import json
import sys
from pathlib import Path

MIN_PYTHON = (3, 8)


def check(results, ok, label_en, label_so, detail="", fix_en="", fix_so=""):
    results.append(ok)
    mark = "PASS" if ok else "FAIL"
    line = f"[{mark}] {label_en} / {label_so}"
    if detail:
        line += f" — {detail}"
    print(line)
    if not ok:
        if fix_en:
            print(f"       Fix: {fix_en}")
        if fix_so:
            print(f"       Hagaaji: {fix_so}")
    return ok


def main():
    team = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd() / "my-team"
    results = []
    print("=" * 60)
    print("Somali Agent Team — Doctor / Dhaqtarka")
    print(f"Team folder / Faylka kooxda: {team}")
    print("=" * 60)

    # 1. Python version
    v = sys.version_info
    check(results, (v.major, v.minor) >= MIN_PYTHON,
          "Python version", "Nooca Python",
          f"{v.major}.{v.minor}.{v.micro}",
          "Install Python 3.8 or newer from python.org and run setup again.",
          "Soo dejiso Python 3.8 ama mid ka cusub python.org, kadibna rakibidda mar kale socodsii.")

    # 2. Team folder + config
    cfg = None
    cfg_path = team / "team.json"
    if cfg_path.exists():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        except Exception:
            cfg = None
    check(results, cfg is not None and all(
        k in cfg for k in ("owner", "target", "language", "roster")),
        "Team config valid", "Habaynta kooxdu way saxan tahay",
        "" if cfg else "team.json missing or broken",
        "Re-run setup: python3 setup/setup.py",
        "Rakibidda mar kale socodsii: python3 setup/setup.py")
    if cfg is None:
        print("=" * 60)
        print("RESULT / NATIIJO: FAIL — Setup failed / Rakibiddu way fashilantay")
        return 1

    target, roster = cfg["target"], cfg["roster"]

    # 3. Agent files for the chosen target
    if target == "codex":
        f = team / "AGENTS.md"
        body = f.read_text(encoding="utf-8") if f.exists() else ""
        missing = [r for r in roster if f"<!-- role: {r} -->" not in body]
        check(results, f.exists() and not missing,
              "Agent file generated (AGENTS.md)", "Faylka wakiillada waa la sameeyay (AGENTS.md)",
              "all roles present" if not missing else f"missing: {', '.join(missing)}",
              "Re-run setup and choose Codex.", "Rakibidda mar kale socodsii oo dooro Codex.")
    elif target == "claude-code":
        f = team / "CLAUDE.md"
        body = f.read_text(encoding="utf-8") if f.exists() else ""
        missing = [r for r in roster if f"<!-- role: {r} -->" not in body]
        subs_missing = [r for r in roster
                        if not (team / ".claude" / "agents" / f"{r}.md").exists()]
        check(results, f.exists() and not missing and not subs_missing,
              "Agent files generated (CLAUDE.md + .claude/agents/)",
              "Faylasha wakiillada waa la sameeyay (CLAUDE.md + .claude/agents/)",
              "all roles present" if not (missing or subs_missing)
              else f"missing: {', '.join(missing + subs_missing)}",
              "Re-run setup and choose Claude Code.", "Rakibidda mar kale socodsii oo dooro Claude Code.")
    elif target == "antigravity":
        f = team / "GEMINI.md"
        body = f.read_text(encoding="utf-8") if f.exists() else ""
        missing = [r for r in roster if f"<!-- role: {r} -->" not in body]
        check(results, f.exists() and not missing,
              "Agent file generated (GEMINI.md)", "Faylka wakiillada waa la sameeyay (GEMINI.md)",
              "all roles present" if not missing else f"missing: {', '.join(missing)}",
              "Re-run setup and choose Antigravity / Gemini.", "Rakibidda mar kale socodsii oo dooro Antigravity / Gemini.")
    elif target == "mausbot":
        check(results, (team / "team-config.yaml").exists(),
              "Platform config generated (team-config.yaml)", "Habaynta barnaamijka waa la sameeyay",
              "", "Re-run setup and choose MausBot.", "Rakibidda mar kale socodsii oo dooro MausBot.")
    elif target == "hermes":
        check(results, (team / "profiles.yaml").exists(),
              "Platform config generated (profiles.yaml)", "Habaynta barnaamijka waa la sameeyay",
              "", "Re-run setup and choose Hermes.", "Rakibidda mar kale socodsii oo dooro Hermes.")

    # 4. Role source files copied
    suffixes = (".so.md", ".md")
    role_missing = [r for r in roster
                    if not any((team / "agents" / f"{r}{s}").exists() for s in suffixes)]
    check(results, not role_missing,
          "Role files copied", "Faylasha doorarka waa la koobiyeeyay",
          "all present" if not role_missing else f"missing: {', '.join(role_missing)}",
          "Re-run setup.", "Rakibidda mar kale socodsii.")

    # 5. Memory present and filled in
    mem = team / "memory" / "MEMORY.md"
    mem_ok = mem.exists() and "[your name]" not in mem.read_text(encoding="utf-8")
    check(results, mem_ok,
          "Memory present and filled in", "Xusuustu way jirtaa waana buuxdaa",
          "", "Re-run setup and answer the name question.",
          "Rakibidda mar kale socodsii oo su'aasha magaca ka jawaab.")

    # 6. Memory writable
    writable = False
    probe = team / "memory" / ".doctor-probe"
    try:
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        writable = True
    except Exception:
        writable = False
    check(results, writable,
          "Memory is writable", "Xusuusta waa la qori karaa",
          "", "Check the folder permissions: the team must be able to write memory/.",
          "Hubi oggolaanshaha faylka: kooxdu waa inay qori kartaa memory/.")

    # 7. Privacy: .gitignore protects memory
    gi = team / ".gitignore"
    gi_ok = gi.exists() and "memory/" in gi.read_text(encoding="utf-8")
    check(results, gi_ok,
          "Privacy: .gitignore protects memory/", "Sir: .gitignore wuxuu ilaaliyaa memory/",
          "", "Add a line 'memory/' to the .gitignore in your team folder — never push memory to a public repo.",
          "Kudar sadar 'memory/' .gitignore-ka faylka kooxdaada — marnaba xusuusta ha u dirin repo dadweyne.")

    print("=" * 60)
    if all(results):
        print("RESULT / NATIIJO: PASS — Setup passed / Rakibiddu way gudubtay")
        print("First mission: not checked / Hawsha koowaad: lama hubin")
        print("Run a live test / Tijaabi hawsha: docs/FIRST-MISSION.md / docs/FIRST-MISSION.so.md")
        return 0
    print("RESULT / NATIIJO: FAIL — Setup failed / Rakibiddu way fashilantay")
    return 1


if __name__ == "__main__":
    sys.exit(main())
