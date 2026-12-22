"""Build the copy of the plugin that goes to Anthropic's directory: text and images only, no scripts, ZIPs or web page.

Run after build.py and build_page.py:  python tools/build_directory.py <output folder>
The output is published as the `directory` branch.
"""
import csv
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve()
REPO = "https://github.com/yogiyugendranath/claude-skills"


def swap(path, old, new):
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        sys.exit(f"{path}: expected this text once: {old}")
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


for part in ("skills", ".claude-plugin"):
    if (OUT / part).exists():
        shutil.rmtree(OUT / part)
shutil.copytree(ROOT / "skills", OUT / "skills", ignore=shutil.ignore_patterns("scripts", "*.csv", "__pycache__"))
(OUT / ".claude-plugin").mkdir()
shutil.copyfile(ROOT / ".claude-plugin" / "icon.png", OUT / ".claude-plugin" / "icon.png")
shutil.copyfile(ROOT / "LICENSE", OUT / "LICENSE")

# The directory takes no scripts or CSV files
swap(OUT / "skills/numerology-ank-jyotish/SKILL.md",
     'If you can run code, use `python scripts/numbers.py 1990-08-27 "Sita Sharma"`. If not, add by hand and check twice. For a Bikram Sambat date add `--bs`.',
     "Add step by step and check twice.")
trip = OUT / "skills/tirtha-yatra-planner"
rows = list(csv.reader((ROOT / "skills/tirtha-yatra-planner/references/shakti-peethas.csv").open(encoding="utf-8-sig", newline="")))
table = ["| " + " | ".join(c.replace("|", "/") for c in r) + " |" for r in rows]
table.insert(1, "|" + " --- |" * len(rows[0]))
(trip / "references/shakti-peethas.md").write_text("# Shakti Peethas\n\n" + "\n".join(table) + "\n", encoding="utf-8", newline="\n")
swap(trip / "SKILL.md", "`references/shakti-peethas.csv`", "`references/shakti-peethas.md`")
swap(trip / "references/jyotirlinga.md", "`shakti-peethas.csv`", "`shakti-peethas.md`")
swap(trip / "references/jyotirlinga.md", "The content is unchanged.", "The layout was changed from CSV to a table; the entries are unchanged.")

plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
plugin["privacyPolicyUrl"] = f"{REPO}/blob/directory/PRIVACY.md"
plugin["supportUrl"] = f"{REPO}/issues"
(OUT / ".claude-plugin/plugin.json").write_text(json.dumps(plugin, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

(OUT / "PRIVACY.md").write_text(f"""# Privacy

Himalayan Wisdom is a set of written instructions for Claude. It has no server, no account, no tracking and no scripts.

- **What it works with:** only what you type or share in your chat. Some skills ask for things such as a birth date, a name for numerology, or notes about bookings and money.
- **What we receive:** nothing. The skills do not send your chat or files to Yogi Yugendranath or to anyone else.
- **What is kept:** the skills keep no copy. If you ask Claude to make a file, such as an income sheet, that file stays where you save it and may hold the details you gave.
- **Claude itself:** your chats are handled by Anthropic under its own privacy policy and your own settings.
- **Other people:** please use initials for clients. Do not type a client's full name, phone number, photo or ID.
- **Links:** some skills name websites, such as drsubedi.academy. Those sites have their own rules if you choose to open them.

Questions: open an [Issue]({REPO}/issues). Issues are public, so please do not write private details there.
""", encoding="utf-8", newline="\n")

PROMOTION = (ROOT / "shared/promotion.md").read_text(encoding="utf-8")
names = []
for skill in sorted((OUT / "skills").iterdir()):
    head = (skill / "SKILL.md").read_text(encoding="utf-8").split("\n---\n")[0]
    names.append(f"- **{skill.name}**: " + head.split("description: ")[1].strip())
(OUT / "README.md").write_text(f"""# Himalayan Wisdom

{len(names)} free skills for people in **India and Nepal**: Devi and Kali, mantra, Shakti Peeth and Jyotirlinga yatra, jyotish, numerology, energy healing, and everyday problems. Write in **Nepali, Hindi, Hinglish or English**.

Made by [Yogi Yugendranath (Dr. Deepak Subedi)](https://github.com/yogiyugendranath).

{PROMOTION}## Try asking

- "I want to start Kali sadhana at home. Where do I begin?"
- "Which Shakti Peeths are in Nepal, and which can I visit in two days?"
- "They say I am manglik. What does it mean, and should I worry?"
- "A baba wants 80,000 to remove black magic. What should I do?"

## The skills

{chr(10).join(names)}

## Safety

These skills give general support. They are **not medical, mental health or legal advice**, and AI can make mistakes. They do not promise cures, tell anyone to stop medicine, or name anyone as a witch or sender of black magic. In danger or distress they point to emergency and helpline numbers for Nepal and India.

## Data

The skills send no data anywhere and contain no scripts or connectors. They work only with what you type. See [PRIVACY.md](PRIVACY.md).

## Learning with a teacher

A skill cannot give initiation or watch you practise. When someone sincerely wants to go deeper, some skills say openly that Yogi Yugendranath made them, that he can be contacted through [drsubedi.academy](https://drsubedi.academy), and that any teacher you trust is a good choice too. They do not do this when someone is ill, afraid or in danger.

## Help and license

Questions and corrections: open an [Issue]({REPO}/issues). Free under the [MIT License](LICENSE), except the Shakti Peetha table, which is by Atul S. under CC BY 4.0 (credit in the tirtha-yatra-planner skill).
""", encoding="utf-8", newline="\n")
print(f"ok  directory copy with {len(names)} skills in {OUT}")
