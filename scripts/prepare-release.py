#!/usr/bin/env python3
"""リリースの準備：版の検査、Release の本文（notes.md）、配布用 ZIP を作る。タグや Release は作らない。

  1. 全 Skill の metadata.version が X.Y.Z の形で、すべて同じであること
  2. CHANGELOG.md に、その版の「## [X.Y.Z] - YYYY-MM-DD」が1つあり、変更の内容が書かれていること
  3. HEAD の skills/<名前>/ を丸ごと収めた design-skills-vX.Y.Z.zip が、検査したファイルと一致すること

Skill の形式・参照先・LICENSE は validate-skills.py が検査する。先にそちらを通しておく。
標準出力にはタグ名（vX.Y.Z）だけを書く。

使い方：python scripts/validate-skills.py && python scripts/prepare-release.py <出力先のフォルダー>
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import yaml

ROOT = Path(__file__).resolve().parent.parent
VERSION_RE = re.compile(r"(0|[1-9][0-9]*)(\.(0|[1-9][0-9]*)){2}")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
FENCE_RE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
COMPARE_LINK_RE = re.compile(r" {0,3}\[(Unreleased|[0-9]+\.[0-9]+\.[0-9]+)\]:\s")  # 末尾の版ごとの比較リンク


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, stdout=subprocess.PIPE).stdout.decode("utf-8")


def skill_files() -> list[str]:
    """HEAD に入っている skills/<名前>/ の全ファイル。"""
    paths = git("ls-tree", "-r", "-z", "--name-only", "HEAD", "--", "skills/").split("\0")
    return sorted(p for p in paths if p.count("/") >= 2)


def read_version(folders: list[str]) -> str:
    versions = {}
    for folder in folders:
        m = FRONTMATTER_RE.match((ROOT / folder / "SKILL.md").read_text(encoding="utf-8"))
        data = yaml.safe_load(m.group(1)) if m else None
        meta = data.get("metadata") if isinstance(data, dict) else None
        versions[folder] = meta.get("version") if isinstance(meta, dict) else None
    listing = "\n".join(f"  {folder}: {v!r}" for folder, v in versions.items())
    if any(not isinstance(v, str) or not VERSION_RE.fullmatch(v) for v in versions.values()):
        sys.exit(f"metadata.version は X.Y.Z の形の文字列で書いてください\n{listing}")
    if len(set(versions.values())) != 1:
        sys.exit(f"metadata.version が Skill の間で一致しません\n{listing}")
    return versions[folders[0]]


def release_notes(text: str, version: str) -> str:
    """CHANGELOG の対象版の節だけを返す。コード例の中の見出しでは区切らず、比較リンクは除く。"""
    heading = re.compile(rf"## \[{re.escape(version)}\] - [0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}}\s*")
    found, inside, fence, body = 0, False, "", []
    for line in text.splitlines():
        mark = FENCE_RE.match(line)
        in_code = bool(fence)
        if fence:
            if mark and mark[1].startswith(fence) and not mark[2].strip():
                fence = ""
        elif mark:
            fence = mark[1]
        elif re.match(r"## ", line):
            inside = bool(heading.fullmatch(line))
            found += inside
            continue
        if inside and (in_code or not COMPARE_LINK_RE.match(line)):
            body.append(line)
    if found != 1:
        sys.exit(f"CHANGELOG.md の「## [{version}] - YYYY-MM-DD」の見出しが {found} 件です（1件必要）")
    notes = "\n".join(body).strip()
    content = re.sub(r"<!--.*?-->", "", notes, flags=re.S)
    if not any(line.strip() and not line.startswith("#") for line in content.splitlines()):
        sys.exit(f"CHANGELOG.md の [{version}] に変更の内容がありません")
    return notes + "\n"


def build_archive(archive: Path, folders: list[str], files: list[str]) -> None:
    git("archive", "--format=zip", "-o", str(archive), "HEAD", "--", *folders)
    with ZipFile(archive) as bundle:
        names = sorted(i.filename for i in bundle.infolist() if not i.is_dir())
        if names != files:
            sys.exit(f"ZIP のファイル一覧が配布対象と違います：{sorted(set(names) ^ set(files))}")
        for name in files:
            if bundle.read(name) != (ROOT / name).read_bytes():
                sys.exit(f"ZIP の内容が検査したファイルと違います：{name}")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("使い方：python scripts/prepare-release.py <出力先のフォルダー>")
    output = Path(sys.argv[1]).resolve()
    dirty = git("status", "--porcelain", "--untracked-files=all", "--", "skills", "CHANGELOG.md")
    if dirty:
        sys.exit(f"ZIP は HEAD から作ります。先に変更をコミットしてください\n{dirty}")

    files = skill_files()
    folders = sorted({"/".join(p.split("/")[:2]) for p in files})
    if not folders:
        sys.exit("skills/ に Skill がありません")
    tag = f"v{read_version(folders)}"
    notes = release_notes((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), tag[1:])

    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"design-skills-{tag}.zip"
    build_archive(archive, folders, files)
    (output / "notes.md").write_text(notes, encoding="utf-8")
    print(f"{archive.name}：{len(folders)} Skill・{len(files)} ファイル", file=sys.stderr)
    print(tag)


if __name__ == "__main__":
    main()
