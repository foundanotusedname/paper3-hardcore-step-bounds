"""Verify arithmetic and Lean in a clean build, then optionally archive the release."""
from pathlib import Path
import argparse
import subprocess
import sys
import zipfile

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--bin", type=Path, help="directory containing lean and lake 4.19.0")
parser.add_argument("--package", action="store_true", help="write manuscript_revision.zip after the finite checks")
args = parser.parse_args()

python = [sys.executable, "-X", "utf8", "-B"]
subprocess.run(python + ["scripts/verify.py"], cwd=base, check=True)
flags = ["--bin", str(args.bin.resolve())] if args.bin else []
subprocess.run(python + ["lean/verify.py"] + flags, cwd=base, check=True)

if args.package:
    names = [
        "README.md", "LICENSE", "CITATION.cff", ".gitignore", ".zenodo.json", "reproduce.py",
        "paper/main.tex", "paper/main.pdf", "paper/refs.bib",
        "lean/lean-toolchain", "lean/lakefile.toml", "lean/verify.py", "lean/logs/axioms.txt",
        "scripts/stepA.py", "scripts/fps.py", "scripts/strictA.py", "scripts/strictA.json",
        "scripts/verify.py", "scripts/verify.log",
    ]
    names.extend("lean/TwoPoint/" + n + ".lean" for n in
                 ("Law", "OrderA", "BandA", "LineA", "EuclidA"))
    formalization = base / "formalization"
    names.extend("formalization/" + name for name in (
        ".gitattributes", "README.md", "lakefile.toml", "lake-manifest.json",
        "lean-toolchain", "proof-index.json", "Pilot.lean",
    ))
    names.extend(path.relative_to(base).as_posix()
                 for path in (formalization / "Pilot").rglob("*.lean"))
    payload = {name: (base / name).read_bytes() for name in sorted(names)}
    target = base / "manuscript_revision.zip"
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in payload.items():
            item = zipfile.ZipInfo(name, date_time=(2026, 12, 16, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, data)
    with zipfile.ZipFile(target) as z:
        if z.testzip() or set(z.namelist()) != set(payload):
            raise SystemExit("Archive integrity error")
    print(f"{target.name}: {len(payload)} files, {target.stat().st_size} bytes")
