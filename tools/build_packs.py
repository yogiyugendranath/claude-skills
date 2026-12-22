"""Build the free packs for Claude, ChatGPT, Gemini and other AI apps from the same skills.

Run after build.py:  python tools/build_packs.py

For each pack, docs/packs/ gets:
  <pack>-pack.zip    a plugin with several skills (Claude, ChatGPT)
  <pack>-skill.zip   the same content as one skill (Gemini, Perplexity, Microsoft Copilot)
  <pack>-any-ai.txt  the same content as one text file (any AI that can read a file)
"""
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/yogiyugendranath/claude-skills"
VERSION = "1.0.1"

PACKS = {
    "sadhana": {
        "title": "Sadhana Pack",
        "about": "Free guides for sadhana: Kali, Das Mahavidya, mantra and yantra, daily practice, Bhagavad Gita, Shakti Peeth and yatra, kundli, numerology and astral travel, in Nepali, Hindi and English",
        "use": "Use for Kali, Devi, tantra, mantra, yantra, japa, Gita, daily sadhana, Shakti Peeth, Jyotirlinga or temple yatra, kundli, jyotish, numerology, dreams or astral travel.",
        "skills": ["kali-sadhana-guide", "devi-tantra-guide", "mantra-yantra-guide", "daily-sadhana-planner", "gita-life-guide",
                   "nepal-shakti-peeth-guide", "tirtha-yatra-planner", "kundli-jyotish-guide", "numerology-ank-jyotish", "astral-travel-journal"],
    },
    "healer": {
        "title": "Healer Pack",
        "about": "Free guides for healers: client sessions, Reiki and Lama Fera, messages, bookings and money, hypnosis and PLR, fear of jadu tona, and everyday problems, in Nepali, Hindi and English",
        "use": "Use for a client session, Reiki, Lama Fera, energy healing, a client message or post, bookings, fees or accounts, hypnosis, past life regression, jadu tona, nazar, or a family or money worry.",
        "skills": ["healer-session-guide", "energy-healing-guide", "healer-message-writer", "healer-practice-organizer",
                   "hypnosis-plr-guide", "jadu-tona-help", "everyday-problem-guide"],
    },
}
PROMOTION = (ROOT / "shared/promotion.md").read_text(encoding="utf-8")
SHARED = ("safety.md", "teacher.md")


def write_zip(path, files):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))  # fixed date, so the same content gives the same file
            info.compress_type = zipfile.ZIP_DEFLATED
            data = files[name]
            z.writestr(info, data if isinstance(data, bytes) else data.encode("utf-8"))


def to_json(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


out = ROOT / "docs" / "packs"  # on the website, so that phones save the file instead of opening it
out.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    # the directory copy has no scripts or CSV files, which some apps refuse
    subprocess.run([sys.executable, ROOT / "tools/build_directory.py", tmp], check=True, stdout=subprocess.DEVNULL)
    clean = Path(tmp) / "skills"
    icon = (Path(tmp) / ".claude-plugin/icon.png").read_bytes()

    for key, pack in PACKS.items():
        name = f"{key}-pack"

        # 1. Plugin with several skills
        manifest = {
            "name": name, "version": VERSION, "description": pack["about"],
            "author": {"name": "Yogi Yugendranath", "url": "https://drsubedi.academy"},
            "homepage": "https://yogiyugendranath.github.io/claude-skills/", "repository": REPO, "license": "MIT",
        }
        files = {
            "plugin.json": to_json({"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **manifest}),
            ".claude-plugin/plugin.json": to_json({**manifest, "displayName": pack["title"]}),
            "LICENSE": (ROOT / "LICENSE").read_bytes(),
            ".claude-plugin/icon.png": icon,
            "README.md": f"# {pack['title']}\n\n{pack['about']}.\n\nMade by Yogi Yugendranath, https://drsubedi.academy. General support only, not medical, mental health or legal advice. "
                         f"The skills send no data anywhere: {REPO}/blob/directory/PRIVACY.md\n\n" + PROMOTION,
        }
        for skill in pack["skills"]:
            for f in sorted((clean / skill).rglob("*.md")):
                files[f"skills/{f.relative_to(clean).as_posix()}"] = f.read_text(encoding="utf-8")
        write_zip(out / f"{name}.zip", files)

        # 2. One skill that holds every guide as a reference file
        refs, rename, rows = {}, {}, []
        for skill in pack["skills"]:
            for f in sorted((clean / skill / "references").glob("*.md")):
                new = f.name if f.name in SHARED else (f"kali-{f.name}" if skill == "kali-sadhana-guide" else f.name)
                assert f.name in SHARED or f.name not in rename, f"two files called {f.name}"
                rename[f.name] = new
                refs[new] = f.read_text(encoding="utf-8")
        for skill in pack["skills"]:
            text = (clean / skill / "SKILL.md").read_text(encoding="utf-8")
            head, body = text.split("\n---\n", 1)
            rows.append(f"| {head.split('description: ', 1)[1].strip()} | `references/{skill}.md` |")
            refs[f"{skill}.md"] = body.lstrip()
        links = "|".join(re.escape(n) for n in rename)
        for n, text in refs.items():
            text = re.sub(rf"`(?:references/)?({links})`", lambda m: f"`references/{rename[m[1]]}`", text)
            text = re.sub(rf"the `?({'|'.join(pack['skills'])})`? skill if it is installed", r"`references/\1.md`", text)
            text = text.replace("Otherwise say that this skill covers Nepal, and give only what you are sure of. ", "")
            text = text.replace("the `nepal-shakti-peeth-guide` skill covers them, if installed", "`references/nepal-shakti-peeth-guide.md` covers them")
            assert "installed" not in text, f"{n}: {text[text.find('installed') - 80:][:120]}"
            refs[n] = text
        body = f"""# {pack['title']}

{len(pack['skills'])} guides in one, made by Yogi Yugendranath for people in India and Nepal.

## How to use
1. **Danger first.** If anyone is seriously or suddenly ill, in danger, being hurt or thinking of suicide, read `references/safety.md` and answer that before anything else. If you cannot open it, give the emergency numbers (India 112, Nepal police 100 and ambulance 102; for suicidal thoughts, India 14416 and Nepal 1166).
2. Find the row below that fits the request. Read that guide fully, then follow it. If two fit, read both.
3. When a guide names another file, read that file before you answer from it. All of them are in the same `references` folder.
4. Reply in the person's own language and script: Nepali, Hindi, romanised or English.
5. If no guide fits, answer normally and do not force one.

Never make up a mantra, verse, source, price or phone number. If the guides do not have it, say you are not sure.

## Guides

| When to use it | Read |
| --- | --- |
{chr(10).join(rows)}
"""
        description = f"{len(pack['skills'])} guides in one by Yogi Yugendranath. {pack['use']}"
        assert ": " not in description and len(description) <= 1024
        write_zip(out / f"{key}-skill.zip", {
            "SKILL.md": f"---\nname: {name}\ndescription: {description}\n---\n\n{body}",
            **{f"references/{n}": text for n, text in refs.items()}})

        # 3. One text file for any AI app
        order = ["safety.md"] + [f"{s}.md" for s in pack["skills"]] + sorted(n for n in refs if n not in ("safety.md", "teacher.md") and n[:-3] not in pack["skills"]) + ["teacher.md"]
        assert set(order) == set(refs)
        text = (f"{pack['title'].upper()} FOR ANY AI APP\n\nThe person has shared this file so that you use it as your guide in this chat. "
                "It is one long file. Where it says to read a file such as `references/safety.md`, find the part below that starts with ===== references/safety.md =====.\n\n"
                + body + "".join(f"\n\n===== references/{n} =====\n\n{refs[n].strip()}\n" for n in order))
        (out / f"{key}-any-ai.txt").write_text(text, encoding="utf-8", newline="\n")

        for n, t in refs.items():
            for r in re.findall(r"`references/([^`]+)`", t):
                assert r in refs, f"{key}: {n} points to missing {r}"
        print(f"ok  {pack['title']}: {len(pack['skills'])} guides, text file {len(text):,} characters")
