import argparse
import json
import sys
from .core import audit_files, audit_hf_repo


def main(argv=None):
    parser = argparse.ArgumentParser(prog="hf-model-audit")
    sub = parser.add_subparsers(dest="command", required=True)
    audit = sub.add_parser("audit")
    audit.add_argument("repo_id")
    audit.add_argument("--json", dest="json_out")
    files = sub.add_parser("audit-files")
    files.add_argument("path")
    args = parser.parse_args(argv)
    if args.command == "audit":
        report = audit_hf_repo(args.repo_id)
    else:
        report = audit_files([x.strip() for x in open(args.path, encoding="utf-8") if x.strip()])
    text = json.dumps(report, indent=2)
    if getattr(args, "json_out", None):
        open(args.json_out, "w", encoding="utf-8").write(text + "\n")
    print(text)
    return 0 if report["ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
