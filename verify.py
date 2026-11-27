"""Check the supplied images, exit statuses, and read-only behavior.

Added for the portfolio review; disk fixtures and their format are course-provided.
Run from the repository root: python3 tests/verify.py
"""
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "clean.img": (0, []),
    "bad_magic.img": (1, ["bad_superblock"]),
    "cycle.img": (1, ["dir_cycle"]),
    "dir_links.img": (1, ["dangling_dirent", "link_count_mismatch"]),
    "dup_block.img": (1, ["duplicate_block"]),
    "leak_block.img": (1, ["leaked_block"]),
    "orphan.img": (1, ["inode_bitmap_mismatch", "orphan_inode"]),
    "unmarked_block.img": (1, ["unmarked_block"]),
}


def run(*args):
    return subprocess.run([str(ROOT / "statimg"), *map(str, args)],
                          capture_output=True, text=True, timeout=5)


def check(condition, description):
    if not condition:
        raise AssertionError(description)


for filename, (status, expected_errors) in CASES.items():
    image = ROOT / "test_imgs" / filename
    before = sha256(image.read_bytes()).digest()
    result = run(image)
    errors = [line.split()[1] for line in result.stdout.splitlines()
              if line.startswith("ERROR ")]
    check(result.returncode == status, f"{filename}: unexpected exit {result.returncode}")
    check(sorted(errors) == sorted(expected_errors), f"{filename}: {errors}")
    summary = "STATUS clean" if not errors else f"STATUS corrupt errors={len(errors)}"
    check(result.stdout.splitlines()[-1] == summary, f"{filename}: wrong summary")
    check(not result.stderr, f"{filename}: unexpected stderr: {result.stderr}")
    check(sha256(image.read_bytes()).digest() == before, f"{filename}: image changed")
    if filename == "clean.img":
        check("ENTRY path=/a.txt inode=1" in result.stdout, "missing original hard link")
        check("ENTRY path=/docs/a_link.txt inode=1" in result.stdout, "missing second hard link")
        check("indirect=18" in result.stdout, "missing indirect block output")
    print(f"PASS {filename}: exit={status}; {summary}; image unchanged")

result = run()
check(result.returncode == 2 and "Usage:" in result.stderr, "usage handling")
print("PASS missing argument: exit=2; usage on stderr")

with tempfile.TemporaryDirectory() as directory:
    missing = Path(directory) / "missing.img"
    result = run(missing)
    check(result.returncode == 2 and "cannot open" in result.stderr, "missing image handling")
    print("PASS missing image: exit=2; diagnostic on stderr")
    truncated = Path(directory) / "truncated.img"
    truncated.write_bytes((ROOT / "test_imgs" / "clean.img").read_bytes()[:-1])
    result = run(truncated)
    check(result.returncode == 2 and "truncated" in result.stderr, "truncated image handling")
    print("PASS truncated image: exit=2; diagnostic on stderr")

print("11 checks passed (8 fixture cases + 3 input/error cases).")
