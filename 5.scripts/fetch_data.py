"""Download the challenge files from Zindi, extract the sources, and verify them.

    export ZINDI_AUTH_TOKEN="..."        # your Zindi session token; this file never reads it from git
    python pipeline/fetch_data.py        # download, extract, verify
    python pipeline/fetch_data.py --list         # just show what the data page publishes
    python pipeline/fetch_data.py --verify-only  # check an existing data directory
    python pipeline/fetch_data.py --hashes       # also check every SHA-256 (re-reads about 1.2 GB)

Everything lands in --dir (default ./data), and the 188 files that SourceManifest.csv
records end up in data/sources/. Re-running skips files that are already there, so it is
safe to interrupt and start again.

The token is a session credential. Keep it in the environment or in an untracked .env file,
never in a notebook cell or a commit.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

BASE_URL = "https://api.zindi.world/v1"
COMPETITION = "GenAI-for-Good-Challenge"
EXPECTED_SOURCES = 188
PLACEHOLDER = "Write your answer here"


def token_from_env_or_dotenv() -> str:
    """ZINDI_AUTH_TOKEN from the environment, else from a .env file beside the repo root."""
    tok = os.environ.get("ZINDI_AUTH_TOKEN", "").strip()
    if tok:
        return tok
    dotenv = Path(__file__).resolve().parents[1] / ".env"
    if dotenv.exists():
        for line in dotenv.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("ZINDI_AUTH_TOKEN") and "=" in line:
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit(
        "no Zindi token found.\n"
        '  export ZINDI_AUTH_TOKEN="..."   (or put ZINDI_AUTH_TOKEN=... in an untracked .env)\n'
        "  Get it from Zindi: open the competition, then read your session token from the\n"
        "  browser's developer tools on an api.zindi.world request. It is a credential."
    )


def list_files(token: str) -> list[dict]:
    """The files the data page publishes, as api.zindi.world reports them."""
    req = urllib.request.Request(
        f"{BASE_URL}/competitions/{COMPETITION}",
        headers={"auth-token": token, "Accept": "application/json", "User-Agent": "cities-qa"})
    with urllib.request.urlopen(req, timeout=120) as r:
        payload = json.load(r).get("data")
    entries = payload.get("datafiles", []) if isinstance(payload, dict) else []
    return [e for e in entries if isinstance(e, dict) and e.get("filename")]


def download(token: str, name: str, target: Path) -> None:
    url = f"{BASE_URL}/competitions/{COMPETITION}/files/{name}?auth_token={token}"
    done = 0
    with urllib.request.urlopen(url, timeout=900) as r, open(target, "wb") as fh:
        while True:
            block = r.read(1 << 20)
            if not block:
                break
            fh.write(block)
            done += len(block)
            if done % (200 << 20) < (1 << 20):
                print(f"    {name}: {done / 1e6:.0f} MB", flush=True)
    print(f"    saved {name} ({done / 1e6:.1f} MB)")


def find_archive(data: Path) -> Path | None:
    """The sources archive. It is published as SourceMaterials.zip, but one file on the data
    page is served under a .json name while actually being a ZIP, so sniff the magic bytes."""
    named = data / "SourceMaterials.zip"
    if named.exists():
        return named
    for candidate in sorted(data.glob("*")):
        if candidate.is_file() and candidate.suffix in (".json", ".zip"):
            with open(candidate, "rb") as fh:
                if fh.read(4) == b"PK\x03\x04":
                    return candidate
    return None


def extract(data: Path, archive: Path) -> int:
    with zipfile.ZipFile(archive) as z:
        for member in z.infolist():
            dest = (data / member.filename).resolve()
            if not str(dest).startswith(str(data.resolve())):
                raise RuntimeError(f"archive member escapes the data directory: {member.filename}")
        z.extractall(data)
    return count_sources(data / "sources")


def count_sources(path: Path) -> int:
    return len(list(path.glob("SRC_*"))) if path.is_dir() else 0


def verify(data: Path, check_hashes: bool) -> bool:
    """Check the extracted tree against SourceManifest.csv: path, byte count, and optionally SHA-256."""
    manifest_path = data / "SourceManifest.csv"
    if not manifest_path.exists():
        print(f"  SourceManifest.csv is not in {data}; cannot verify")
        return False
    with open(manifest_path, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    problems, sizes_ok = [], 0
    for row in rows:
        path = data / row["File"]
        if not path.exists():
            problems.append(f"missing {row['File']}")
        elif path.stat().st_size != int(row["Bytes"]):
            problems.append(f"bytes {row['File']}: {path.stat().st_size} != {row['Bytes']}")
        else:
            sizes_ok += 1
    if check_hashes:
        for row in rows:
            path = data / row["File"]
            if not path.exists():
                continue
            digest = hashlib.sha256()
            with open(path, "rb") as fh:
                for block in iter(lambda: fh.read(1 << 22), b""):
                    digest.update(block)
            if digest.hexdigest() != row["SHA256"]:
                problems.append(f"sha256 {row['File']}")
        print(f"  hashed {sizes_ok} files")
    n_sources = count_sources(data / "sources")
    print(f"  {len(rows)} manifest records, {sizes_ok} byte counts match, "
          f"{n_sources} extracted source files, {len(problems)} problems")
    for problem in problems[:20]:
        print(f"    {problem}")
    return len(rows) == EXPECTED_SOURCES and n_sources == EXPECTED_SOURCES and not problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dir", default="data", help="where the files go (default: ./data)")
    ap.add_argument("--list", action="store_true", help="list the published files and stop")
    ap.add_argument("--verify-only", action="store_true", help="verify an existing directory, download nothing")
    ap.add_argument("--hashes", action="store_true", help="also verify every SHA-256 (slow)")
    args = ap.parse_args()

    data = Path(args.dir).resolve()
    data.mkdir(parents=True, exist_ok=True)

    if args.verify_only:
        print(f"verifying {data}")
        return 0 if verify(data, args.hashes) else 1

    token = token_from_env_or_dotenv()

    print("files published for this competition:")
    entries = list_files(token)
    for e in entries:
        size = e.get("filesize") or e.get("size") or 0
        print(f"  {e['filename']:<48} {size / 1e6:>10.1f} MB")

    if args.list:
        return 0

    for e in entries:
        name = e["filename"]
        target = data / name
        if target.exists() and target.stat().st_size > 0:
            print(f"  have {name} ({target.stat().st_size / 1e6:.1f} MB)")
            continue
        print(f"  downloading {name}")
        download(token, name, target)

    if count_sources(data / "sources") >= EXPECTED_SOURCES:
        print(f"sources already extracted in {data / 'sources'}")
    else:
        archive = find_archive(data)
        if archive is None:
            print(f"no sources archive found in {data}", file=sys.stderr)
            return 1
        print(f"extracting {archive.name} into {data}")
        print(f"  {extract(data, archive)} source files in {data / 'sources'}")

    ok = verify(data, args.hashes)
    if ok:
        print(f"\nready. Point the pipeline at it:\n  export MQA_DATA_DIR=\"{data}\"")
        return 0
    print("\nthe data does not match SourceManifest.csv", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
