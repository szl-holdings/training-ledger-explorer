"""Live explorer for SZL Holdings wave-logs training-ledger receipts.

Lists, shows, and sha-verifies lap receipts published to the
SZLHOLDINGS/wave-logs dataset. Honest by design: verify only ever reports
what was measured, and never claims a match it did not compute.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

from huggingface_hub import HfApi, hf_hub_download

WAVE_LOGS = "SZLHOLDINGS/wave-logs"


def _api() -> HfApi:
    token = os.environ.get("HF_TOKEN")
    return HfApi(token=token if token else None)


def list_folder(path: str | None, day: str | None) -> list[str]:
    """Return receipt file paths under a folder in wave-logs."""
    if day and not path:
        path = f"mesh/dream-team/{day}"
    if not path:
        raise SystemExit("provide --path or --day")
    api = _api()
    tree = api.list_repo_tree(WAVE_LOGS, path_in_repo=path, repo_type="dataset", recursive=True)
    return [e.path for e in tree if getattr(e, "size", None) is not None]


def show_receipt(path_in_repo: str) -> None:
    local = hf_hub_download(
        repo_id=WAVE_LOGS, filename=path_in_repo, repo_type="dataset",
        token=os.environ.get("HF_TOKEN") or None,
    )
    with open(local, "r", encoding="utf-8") as fh:
        print(fh.read())


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(local_path: str, path_in_repo: str) -> int:
    """Iron rule: sha256 of local file must equal sha256 of the Hub copy."""
    local_sha = sha256_file(local_path)
    remote = hf_hub_download(
        repo_id=WAVE_LOGS, filename=path_in_repo, repo_type="dataset",
        token=os.environ.get("HF_TOKEN") or None,
    )
    remote_sha = sha256_file(remote)
    match = local_sha == remote_sha
    print(json.dumps({
        "local": local_path, "local_sha256": local_sha,
        "remote": path_in_repo, "remote_sha256": remote_sha,
        "match": match,
    }, indent=1))
    return 0 if match else 1


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="szl-tle", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    pl = sub.add_parser("list", help="list receipt files in wave-logs")
    pl.add_argument("--path", help="folder path in repo, e.g. mesh/dream-team/20261207/dt13-lap")
    pl.add_argument("--day", help="YYYYMMDD; expands to mesh/dream-team/<day>")
    ps = sub.add_parser("show", help="download and print a receipt")
    ps.add_argument("path_in_repo")
    pv = sub.add_parser("verify", help="sha256-verify a local file against the Hub copy")
    pv.add_argument("local_path")
    pv.add_argument("path_in_repo")
    args = p.parse_args(argv)
    if args.cmd == "list":
        for f in list_folder(args.path, args.day):
            print(f)
        return 0
    if args.cmd == "show":
        show_receipt(args.path_in_repo)
        return 0
    if args.cmd == "verify":
        return verify(args.local_path, args.path_in_repo)
    return 2


if __name__ == "__main__":
    sys.exit(main())
