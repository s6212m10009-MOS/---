"""ติดตั้งสกิลทำวิดีโอจาก GitHub ลง ~/.claude/skills (ใช้ได้ทั้ง Windows / Mac / Linux ต้องมี git)

ล็อก commit ที่ตรวจโค้ดแล้ว (24 ธ.ค. 2569) โค้ดของคนอื่นไม่ถูกเก็บใน repo นี้
  python install_video_skills.py              # ติดตั้งทั้งหมด (ข้ามสกิลที่มีอยู่แล้ว)
  python install_video_skills.py --force      # ติดตั้งทับ
  python install_video_skills.py --only motion-kit cinecode
เสร็จแล้วเปิดเซสชัน Claude Code ใหม่ถ้ายังไม่เห็นสกิล
"""
import argparse
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

DEST = Path.home() / ".claude" / "skills"
# (repo, commit, {ชื่อสกิล: โฟลเดอร์ใน repo}) — None = ทุกสกิลใน .claude/skills ของ repo นั้น
SOURCES = [
    ("sarpstar/cinecode", "610a8504f8348475ba788082deb576d3ea28348b", {"cinecode": "."}),
    ("kiselas/every-frame-is-code", "2b8d6489aab56adbf09e842aa6e76e834efb47d8", {"motion-kit": "."}),
    ("vincentwei1021/video-shotcraft", "91678a4e27c034be1143b043f92bb5b7b56951ed", {"video-shotcraft": "."}),
    ("sub-level/marketing-videos", "696073f596079c137cb8dffa00c4bb56dc508308", None),
    ("mylxsw/cinematic-video-skill", "0fbcccc997f594352dfca1c82cafd389667a264a", {"cinematic-video": "."}),
    ("vibegameengine/video-motion-craft", "c17ab30ee376379c84d84315b886ae4282d7a96c", {"video-motion-craft": "."}),
    ("berlinify/motion-lab", "06daab8f3cd96c3a590786197f862d7a3ec95bcf", None),
]


def git(*args, cwd):
    env = {**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"}
    subprocess.run(["git", "-c", "core.longpaths=true", *args], cwd=cwd, env=env, check=True)


def writable_then_retry(func, path, _exc):
    os.chmod(path, stat.S_IWRITE)   # ไฟล์ใน .git บน Windows เป็น read-only
    func(path)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="ติดตั้งทับของเดิม")
    ap.add_argument("--only", nargs="+", help="ติดตั้งเฉพาะชื่อสกิลเหล่านี้")
    a = ap.parse_args()
    DEST.mkdir(parents=True, exist_ok=True)
    done, failed = set(), []
    for repo, sha, skills in SOURCES:
        if a.only and skills and not set(skills) & set(a.only):
            continue
        if skills and not a.force and all((DEST / n).exists() for n in skills):
            print("มีอยู่แล้ว ข้าม:", *skills)
            done |= set(skills)
            continue
        tmp = Path(tempfile.mkdtemp(prefix="skill-"))
        try:
            git("init", "-q", cwd=tmp)
            git("fetch", "-q", "--depth", "1", f"https://github.com/{repo}", sha, cwd=tmp)
            git("checkout", "-q", "FETCH_HEAD", cwd=tmp)
            found = skills or {p.parent.name: p.parent.relative_to(tmp)
                               for p in sorted((tmp / ".claude" / "skills").glob("*/SKILL.md"))}
            for name, sub in found.items():
                if a.only and name not in a.only:
                    continue
                target = DEST / name
                if target.exists():
                    done.add(name)
                    if not a.force:
                        print("มีอยู่แล้ว ข้าม:", name)
                        continue
                    shutil.rmtree(target, onerror=writable_then_retry)
                shutil.copytree(tmp / sub, target, ignore=shutil.ignore_patterns(".git", ".github"))
                done.add(name)
                print("ติดตั้งแล้ว:", name, f"({repo})")
        except (subprocess.CalledProcessError, OSError) as e:
            failed.append(repo)
            print("ไม่สำเร็จ:", repo, e)
        finally:
            shutil.rmtree(tmp, onerror=writable_then_retry)
    missing = set(a.only or []) - done
    if missing:
        print("ไม่พบสกิลชื่อ:", *sorted(missing))
    if failed or missing:
        sys.exit(1)


if __name__ == "__main__":
    main()
