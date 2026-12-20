#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_pipeline.py -- single entry point. Run from this folder, in this order:

    python run_pipeline.py selftest   check the statistics on known values
    python run_pipeline.py step1      build the blind sheets (already done in this package)
    python run_pipeline.py lock       fingerprint Coder B's returned pass-1 sheet (P)
    python run_pipeline.py analyze    compute agreement and the numbers for the reply
    python run_pipeline.py check      list placeholders still left in 05_reviewer_response/

On Windows use `py` instead of `python` if `python` is not found.
"""
import datetime, glob, hashlib, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
J = lambda *p: os.path.join(ROOT, *p)  # noqa: E731
TABLE = J("00_author_only", "supplementary_classification_table_with_pubtype.csv")
KEY = J("00_author_only", "AUTHOR_KEY_do_not_share.csv")
PASS1_BLANK = J("01_send_to_coder_B_pass1", "pass1_P_only.csv")
PASS2_BLANK = J("02_send_to_coder_B_pass2_AFTER_LOCK", "pass2_D3_only.csv")
PASS1_FILLED = J("03_returned_by_coder_B", "pass1_P_FILLED.csv")
PASS2_FILLED = J("03_returned_by_coder_B", "pass2_D3_FILLED.csv")
LOCK = J("04_results", "pass1_lock.txt")
RESULTS = J("04_results", "final")


def run(cmd):
    print("$", " ".join(cmd))
    return subprocess.call(cmd)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def need(path, hint):
    if not os.path.exists(path):
        sys.exit(f"ERROR: missing {os.path.relpath(path, ROOT)}\n  {hint}")


def step1(args):
    force = "--force" in args
    if any(os.path.exists(p) for p in (PASS1_BLANK, PASS2_BLANK, KEY)) and not force:
        sys.exit("ERROR: the blind sheets already exist and may already be with Coder B.\n"
                 "Regenerating is refused by default. Use `step1 --force` only if you are sure.")
    cmd = [sys.executable, J("scripts", "make_sheets.py"), TABLE, "--out-dir", J("_tmp_sheets")]
    if "--fillers" in args:   # targeted mode: only N random decoys
        cmd += ["--fillers", args[args.index("--fillers") + 1]]
    else:                     # default: the whole corpus
        cmd += ["--all"]
    shutil.rmtree(J("_tmp_sheets"), ignore_errors=True)
    code = run(cmd)
    if code:
        sys.exit(code)
    shutil.move(J("_tmp_sheets", "pass1_P_only.csv"), PASS1_BLANK)
    shutil.move(J("_tmp_sheets", "pass2_D3_only.csv"), PASS2_BLANK)
    shutil.move(J("_tmp_sheets", "AUTHOR_KEY_do_not_share.csv"), KEY)
    shutil.rmtree(J("_tmp_sheets"), ignore_errors=True)
    print("\nDONE. Give Coder B ONLY the folder 01_send_to_coder_B_pass1/.")


def lock():
    need(PASS1_FILLED, "Save Coder B's filled pass-1 sheet as 03_returned_by_coder_B/pass1_P_FILLED.csv")
    if os.path.exists(PASS2_FILLED):
        print("[WARNING] the pass-2 sheet already exists: locking now does not prove that P was fixed "
              "before D3.")
    digest = sha256(PASS1_FILLED)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    with open(LOCK, "a", encoding="utf-8") as f:
        f.write(f"{stamp}  sha256={digest}  file=pass1_P_FILLED.csv\n")
    print(f"Locked: sha256={digest}\n  written to {os.path.relpath(LOCK, ROOT)}")
    print("Now you may send 02_send_to_coder_B_pass2_AFTER_LOCK/ to Coder B.")


def analyze():
    need(PASS1_FILLED, "Coder B's filled pass-1 sheet is missing.")
    need(PASS2_FILLED, "Coder B's filled pass-2 sheet is missing (03_returned_by_coder_B/pass2_D3_FILLED.csv).")
    if not os.path.exists(LOCK):
        print("[WARNING] no lock file: run `python run_pipeline.py lock` right after receiving pass 1.")
    elif sha256(PASS1_FILLED) not in open(LOCK, encoding="utf-8").read():
        print("[WARNING] the pass-1 sheet differs from the locked version (sha256 mismatch).")
    sys.exit(run([sys.executable, J("scripts", "analyze.py"), "--table", TABLE, "--key", KEY,
                  "--pass1", PASS1_FILLED, "--pass2", PASS2_FILLED, "--out-dir", RESULTS]))


def check():
    hits = 0
    for path in sorted(glob.glob(J("05_reviewer_response", "*"))):
        if os.path.isfile(path):
            for i, line in enumerate(open(path, encoding="utf-8"), 1):
                if "<<" in line:
                    hits += line.count("<<")
                    print(f"  {os.path.basename(path)}:{i}: {line.strip()[:100]}")
    print(f"\n{hits} placeholder(s) left." + ("" if hits else " Ready to send."))
    sys.exit(1 if hits else 0)


def main():
    cmds = {"selftest", "step1", "lock", "analyze", "check"}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(1)
    c = sys.argv[1]
    if c == "selftest":
        sys.exit(run([sys.executable, J("scripts", "analyze.py"), "--selftest"]))
    {"step1": lambda: step1(sys.argv[2:]), "lock": lock, "analyze": analyze, "check": check}[c]()


if __name__ == "__main__":
    main()
