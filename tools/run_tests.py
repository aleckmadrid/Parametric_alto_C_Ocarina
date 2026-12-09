"""Run every test suite of the project at the same time and print one summary (plain Python).

    python tools/run_tests.py                 # all five suites; the Blender suite runs as one Blender per test file or class,
                                              # about 10 minutes before the split by class
    python tools/run_tests.py --serial        # one process after the other, as until 2026-12-09 (about 22 minutes)
    python tools/run_tests.py kernel plain    # only the suites named: kernel, plain, study, blender, extension

    kernel      python -m unittest discover -s kernel                 the acoustic kernel (standard library)
    plain       python -m unittest discover -s tests                  the add-on's modules that need no Blender
    study       python -m unittest discover -s Analizes_ocarinas/ECAN3_experimental/tools    the cell network of the
                                                                      chamber studies (docs/14), against closed forms
    blender     blender -b --factory-startup --python-exit-code 1 --python tests/run_blender_tests.py     cavities, bodies, stages
    extension   python -m unittest discover -s tests/extension        pack the zip, install it in a temporary
                                                                      Blender profile, build a body with it

The Blender program is taken from the environment variable BLENDER, then from PATH, then from the Windows install path.
The exit code is 0 when every suite that ran is green. A suite that prints no test count has failed (2026-12-07): Blender
exits 0 when its script crashes or is missing, hence --python-exit-code.
"""
from __future__ import annotations

import os
import pathlib
import re
import shutil
from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLENDER = os.environ.get("BLENDER") or shutil.which("blender") or r"C:\Program Files\Blender Foundation\Blender 5.1\blender.exe"
BLENDER_RUN = [BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", "tests/run_blender_tests.py"]
# A suite is one or more commands. The Blender suite is one Blender for each test file (2026-12-09): each builds its own
# bodies into its own temporary folder, and the runner picks tests by a name in their id. A new test file joins by itself.
BY_CLASS = ("test_shell_edit",)     # the longest file (about 10 of the suite's 19 minutes): one Blender for each of its classes
WORKERS = 8                         # processes at a time


def picks(f) -> list:
    """The names that select a Blender test file's tests: the file, or each of its classes."""
    if f.stem not in BY_CLASS:
        return [f.stem + "."]
    return [f"{f.stem}.{c}." for c in re.findall(r"^class (Test\w+)", f.read_text(encoding="utf-8"), flags=re.M)]


SUITES = {
    "kernel": [[sys.executable, "-m", "unittest", "discover", "-s", "kernel"]],
    "plain": [[sys.executable, "-m", "unittest", "discover", "-s", "tests"]],
    "study": [[sys.executable, "-m", "unittest", "discover", "-s", "Analizes_ocarinas/ECAN3_experimental/tools"]],
    "blender": [BLENDER_RUN + ["--", pick] for f in sorted((ROOT / "tests" / "blender").glob("test_*.py")) for pick in picks(f)],
    "extension": [[sys.executable, "-m", "unittest", "discover", "-s", "tests/extension"]],
}


def run(job):
    name, command, env = job
    t0 = time.time()
    r = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    text = (r.stdout or "") + (r.stderr or "")
    ran = re.findall(r"Ran (\d+) tests? in", text)
    skipped = re.findall(r"skipped[= ](\d+)", text)
    last = [ln for ln in text.splitlines() if ln.startswith(("FAIL:", "ERROR:"))]      # which tests, 2026-12-09
    last += [ln for ln in text.splitlines() if ln.strip()][-12:]
    return dict(name=name, command=command, code=r.returncode, ran=int(ran[-1]) if ran else None,
                skipped=int(skipped[-1]) if skipped else 0, last=last, seconds=time.time() - t0)


def main(argv) -> int:
    serial = "--serial" in argv
    names = [a for a in argv if a != "--serial"] or list(SUITES)
    unknown = [n for n in names if n not in SUITES]
    if unknown:
        print(f"unknown suite: {', '.join(unknown)}; known: {', '.join(SUITES)}")
        return 2
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    jobs = [(name, command, env) for name in names for command in SUITES[name]]
    t0 = time.time()
    with ThreadPoolExecutor(1 if serial else WORKERS) as pool:
        done = list(pool.map(run, jobs))
    rows, code = [], 0
    for name in names:
        parts = [d for d in done if d["name"] == name]
        # a part that prints no test count has failed: Blender exits 0 when its script is missing
        # nor is a part green when every test in it was skipped (the extension suite without Blender), 2026-12-09
        bad = [d for d in parts if d["code"] or not d["ran"] or d["skipped"] >= d["ran"]]
        for d in parts:
            print(f"=== {name}: {' '.join(d['command'])}\n    {d['ran']} tests, {d['skipped']} skipped, exit code {d['code']}, {d['seconds']:.0f} s", flush=True)
            if d in bad:
                print("\n".join(d["last"]).encode("ascii", "replace").decode("ascii"))
        code = code or int(bool(bad) or not parts)
        rows.append((name, sum(d["ran"] or 0 for d in parts), sum(d["skipped"] for d in parts),
                     "OK" if parts and not bad else f"FAILED ({len(bad)} of {len(parts)} processes)", max(d["seconds"] for d in parts)))
    print("\n| Suite | Tests | Skipped | Result | Time |\n| --- | --- | --- | --- | --- |")
    for name, ran, skipped, result, seconds in rows:
        print(f"| {name} | {ran} | {skipped} | {result} | {seconds:.0f} s |")
    print(f"\nAll together: {time.time() - t0:.0f} s" + ("" if serial else " (the suites ran at the same time)"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
