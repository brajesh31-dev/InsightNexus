"""Check GitHub-generated source ZIP and tar.gz for the exact checked-out commit.

Download only public, exact-SHA archives. Never extract or execute archive members.
Compare every regular file against its Git blob, rejecting unexpected paths,
duplicate files, symlinks, special entries and mismatched content.
"""
import hashlib
import io
from pathlib import Path, PurePosixPath
import re
import subprocess
import tarfile
from urllib.request import urlopen
import zipfile

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/brajesh31-dev/InsightNexus"
MAX_ARCHIVE = 8 * 1024 * 1024

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def expected_tree(sha):
    result = {}
    for entry in git("ls-tree", "-rz", sha).split(b"\0"):
        if not entry:
            continue
        metadata, name = entry.split(b"\t", 1)
        mode, kind, blob = metadata.decode("ascii").split()
        if kind != "blob" or mode not in ("100644", "100755"):
            raise ValueError("Unexpected Git object or mode")
        path = name.decode("utf-8")
        result[path] = blob
    if not result or "LICENSE" not in result or "NOTICE.md" not in result:
        raise ValueError("Required license or provenance notice missing")
    return result

def relative(name, root, directory=False):
    parts = PurePosixPath(name.rstrip("/")).parts
    if not parts or parts[0] != root or any(p in (".", "..") for p in name.split("/")) or "\\" in name:
        raise ValueError("Unexpected archive path: " + name)
    if len(parts) == 1 and not directory:
        raise ValueError("Unexpected root file")
    return "/".join(parts[1:])

def check_file(path, data, expected, found):
    if path not in expected or path in found:
        raise ValueError("Unexpected or duplicate file: " + path)
    digest = subprocess.check_output(["git", "hash-object", "--stdin"], cwd=ROOT, input=data).decode("ascii").strip()
    if digest != expected[path]:
        raise ValueError("Git blob mismatch: " + path)
    found.add(path)

def check_dir(path, expected):
    if path and not any(p.startswith(path + "/") for p in expected):
        raise ValueError("Unexpected directory: " + path)

def download(sha, suffix):
    with urlopen(f"{REPO}/archive/{sha}.{suffix}", timeout=30) as response:
        data = response.read(MAX_ARCHIVE + 1)
    if len(data) > MAX_ARCHIVE:
        raise ValueError("Archive exceeds small project size limit")
    return data

def check_zip(data, root, expected):
    found = set()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in archive.infolist():
            path = relative(member.filename, root, member.is_dir())
            mode = (member.external_attr >> 16) & 0o170000
            if member.is_dir():
                check_dir(path, expected)
                continue
            if mode not in (0, 0o100000) or member.file_size > MAX_ARCHIVE:
                raise ValueError("Nonregular or oversized ZIP entry")
            check_file(path, archive.read(member), expected, found)
    if found != set(expected):
        raise ValueError("ZIP missing tracked files")
    return len(found)

def check_tar(data, root, expected):
    found = set()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for member in archive:
            path = relative(member.name, root, member.isdir())
            if member.isdir():
                check_dir(path, expected)
                continue
            if not member.isfile() or member.size > MAX_ARCHIVE:
                raise ValueError("Nonregular or oversized TAR entry")
            stream = archive.extractfile(member)
            if stream is None:
                raise ValueError("Unreadable TAR entry")
            with stream:
                check_file(path, stream.read(MAX_ARCHIVE + 1), expected, found)
    if found != set(expected):
        raise ValueError("TAR missing tracked files")
    return len(found)

def main():
    sha = git("rev-parse", "HEAD").decode("ascii").strip()
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid commit SHA")
    expected = expected_tree(sha)
    root = "InsightNexus-" + sha
    for suffix, check in (("zip", check_zip), ("tar.gz", check_tar)):
        data = download(sha, suffix)
        count = check(data, root, expected)
        print(f"PASS GitHub source {suffix}: {sha}, {count} exact Git blobs, sha256={hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()
