"""Copy the shared safety file into every skill (and teacher.md where it is used), check the skills, and make the ZIP downloads.

Run from anywhere:  python tools/build.py
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_DESCRIPTION = 200  # keeps uploads to claude.ai safe

errors = []
for skill in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
    (skill / "references").mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "shared" / "safety.md", skill / "references" / "safety.md")

    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    if "`references/teacher.md`" in text:
        shutil.copyfile(ROOT / "shared" / "teacher.md", skill / "references" / "teacher.md")
    head = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not head:
        errors.append(f"{skill.name}: header must have only name and description")
        continue
    name, description = head.groups()
    if name != skill.name:
        errors.append(f"{skill.name}: name in SKILL.md is {name}")
    if len(description) > MAX_DESCRIPTION:
        errors.append(f"{skill.name}: description is {len(description)} characters")
    if ": " in description:
        errors.append(f"{skill.name}: description contains ': ', which breaks the header")
    for ref in re.findall(r"`(references/[^`]+)`", text):
        if not (skill / ref).exists():
            errors.append(f"{skill.name}: missing {ref}")

    target = ROOT / "downloads" / f"{skill.name}.zip"
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(skill.parent).as_posix())
    print(f"ok  {skill.name}  ({len(description)} characters)")

if errors:
    sys.exit("PROBLEMS:\n" + "\n".join(errors))
