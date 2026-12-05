#!/usr/bin/env python3
"""
Build reproducible, POSIX-path Agent Skills release ZIPs for Writing Craft.

Outputs three archives into --out-dir (default: ./dist):
  1. humanize-prose.zip               Universal script-free pure-Markdown skill (default for Web/Desktop
                                      chat apps such as Gemini Web/Mac, ChatGPT, and Claude without
                                      Code Execution; zero scripts/ or executable code).
  2. humanize-prose-with-scripts.zip  Full skill bundle including scripts/stylometry_audit.py (for
                                      Claude Web/Desktop with Code Execution enabled or Python sandboxes).
  3. academic-originality.zip         Universal script-free pure-Markdown skill (all platforms).
"""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

FORBIDDEN_EXTS = {".py", ".pyc", ".pyo", ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd", ".exe", ".js", ".ts"}

WEB_WORKFLOW_REPLACEMENT = """## Detection-Before-Edit Audit Workflow (For Existing Drafts)

1. **Structural & semantic scan first:** Load only the references matching your task and genre (`patterns-en.md` / `patterns-zh.md`, `genre-playbooks.md`, `author-voice-profile.md`, `revision-mode.md` strictly for tracked interactive diffs, and `narrative-dialogue.md` strictly for `narrative` or scene-heavy `literary` nonfiction—never for `academic` or pure `report`), then pick Track A (Human-Draft Light Polish), Track B (De-AI Surgery), or Track D (`audit-only` / `revision-mode`).
2. **Apply authorized scope & 4-Stage Surgical Order (Freeze → Hard Logic/Units/Referents → Surgical Pattern & Deletion/Specificity Cuts → Seam Read-Through)**—or stop after reporting findings in `audit-only` mode—preserving every invariant fact, number, unit, citation scope, authorship cue, plot outcome, and markdown structure. Return clean prose unchanged (clean No-Op) when zero edits are justified.
3. **Final 3-Question Self-Check:**
   - *(a) Seam & voice check:* Read edited spans **with their untouched before/after neighbor sentences** (on Track A human drafts, audit **only your own edits** for introduced AI clichés, aphorisms, or stripped handwriting).
   - *(b) Bidirectional fidelity & attribution:* Can every fact, number, unit, hedge, unattributed-claim caveat, term, figure/table label, ownership cue (`our / 本文提出`), citation scope, and character/plot state be traced 100% to the original draft?
   - *(c) Genre & calibration discipline:* Does the Abstract hold a natural Problem → Method → Result arc with limitations separated (`academic`), does the report stay BLUF (`report`), or do perspective/dialogue/pacing hold cleanly (`narrative`)—with natural slack and zero fake staccato?
"""


def make_web_skill_md(raw_text: str) -> str:
    """Adapt humanize-prose/SKILL.md for script-free web/chat skill environments."""
    normalized = raw_text.replace("\r\n", "\n")

    workflow_re = re.compile(
        r"## Detection-Before-Edit Audit Workflow \(For Existing Drafts\)\n.*?(?=\n## Long-Document Pipeline)",
        re.S,
    )
    updated, count_wf = workflow_re.subn(WEB_WORKFLOW_REPLACEMENT.rstrip("\n"), normalized, count=1)
    if count_wf != 1:
        raise RuntimeError("Failed to replace Detection-Before-Edit Audit Workflow section in humanize-prose/SKILL.md")

    stage3_old = "**Stage 3 — Offline Structural Audit + Cold Semantic Check:** Run `stylometry_audit.py` and verify seven closed criteria:"
    stage3_new = "**Stage 3 — Cold Structural & Semantic Audit:** Verify seven closed criteria:"
    if stage3_old not in updated:
        raise RuntimeError("Failed to find Stage 3 stylometry_audit.py sentence in humanize-prose/SKILL.md")
    updated = updated.replace(stage3_old, stage3_new, 1)

    stage4_old = "Fix only flagged spots, re-run `stylometry_audit.py --compare before.json`, and verify"
    stage4_new = "Fix only flagged spots and verify"
    if stage4_old not in updated:
        raise RuntimeError("Failed to find Stage 4 stylometry_audit.py sentence in humanize-prose/SKILL.md")
    updated = updated.replace(stage4_old, stage4_new, 1)

    for forbidden_token in ("stylometry_audit", "scripts/", "python ", "python3 ", "pandoc "):
        if forbidden_token in updated.lower():
            raise RuntimeError(f"Unexpected script/CLI token {forbidden_token!r} left in script-free SKILL.md")

    return updated


def iter_skill_files(skill_dir: Path, include_scripts: bool) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(skill_dir).parts
        if "__pycache__" in rel_parts or path.suffix.lower() in {".pyc", ".pyo"} or path.name == ".DS_Store":
            continue
        if not include_scripts and ("scripts" in rel_parts or path.suffix.lower() in FORBIDDEN_EXTS):
            continue
        files.append(path)
    return files


def write_zip(
    zip_path: Path,
    skill_dir: Path,
    include_scripts: bool,
    skill_md_transform=None,
) -> list[str]:
    skill_name = skill_dir.name
    files = iter_skill_files(skill_dir, include_scripts=include_scripts)
    entries: list[str] = []

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for file_path in files:
            rel_posix = file_path.relative_to(skill_dir).as_posix()
            arcname = f"{skill_name}/{rel_posix}"
            if not include_scripts and file_path.suffix.lower() != ".md":
                raise RuntimeError(f"Non-Markdown file {arcname} cannot be included in script-free archive {zip_path.name}")

            if rel_posix == "SKILL.md" and skill_md_transform is not None:
                data = skill_md_transform(file_path.read_text(encoding="utf-8")).encode("utf-8")
            else:
                data = file_path.read_bytes()

            info = zipfile.ZipInfo(arcname, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, data)
            entries.append(arcname)

    return entries


def build_all(out_dir: Path) -> dict[str, list[str]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    results: dict[str, list[str]] = {}

    hp_dir = SKILLS_DIR / "humanize-prose"
    ao_dir = SKILLS_DIR / "academic-originality"

    results["humanize-prose.zip"] = write_zip(
        out_dir / "humanize-prose.zip",
        hp_dir,
        include_scripts=False,
        skill_md_transform=make_web_skill_md,
    )
    results["humanize-prose-with-scripts.zip"] = write_zip(
        out_dir / "humanize-prose-with-scripts.zip",
        hp_dir,
        include_scripts=True,
    )
    results["academic-originality.zip"] = write_zip(
        out_dir / "academic-originality.zip",
        ao_dir,
        include_scripts=False,
    )
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Writing Craft Agent Skills release ZIPs.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=REPO_ROOT / "dist",
        help="Output directory for generated ZIP files (default: ./dist)",
    )
    args = parser.parse_args()
    results = build_all(args.out_dir)
    for name, entries in results.items():
        size = (args.out_dir / name).stat().st_size
        print(f"[OK] {name} ({size:,} bytes, {len(entries)} files)")
        for entry in entries:
            print(f"     - {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
