"""Package a fresh source archive, extract it, and compile its contents three times."""
import argparse
import datetime as dt
import hashlib
import os
from pathlib import Path
import re
import subprocess
import zipfile

SOURCE = Path(__file__).resolve().parent / "source"
EPOCH = 1798800000
STAMP = dt.datetime.fromtimestamp(EPOCH, dt.timezone.utc).timetuple()[:6]


def build(out):
    out = out.resolve()
    if out.is_relative_to(SOURCE):
        raise SystemExit("Choose a new destination outside source/")
    out.mkdir(parents=True, exist_ok=False)
    archive = out / "arxiv-submission.zip"
    inputs = [SOURCE / 'main.tex']
    for folder in ('sections', 'proofs', 'anc'):
        for path in sorted((SOURCE / folder).iterdir()):
            permitted = {'.py', '.md', '.jsonl', '.tsv'} if folder == 'anc' else {'.tex'}
            if path.is_file() and not path.is_symlink() and path.suffix in permitted:
                inputs.append(path)
    with zipfile.ZipFile(archive, 'x') as z:
        for path in inputs:
            info = zipfile.ZipInfo(path.relative_to(SOURCE).as_posix(), STAMP)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes(), zipfile.ZIP_DEFLATED, compresslevel=9)
    clean = out / "submission"
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise SystemExit("Archive failed CRC check")
        z.extractall(clean)
    for path in inputs:
        if (clean / path.relative_to(SOURCE)).read_bytes() != path.read_bytes():
            raise SystemExit(f"Source mismatch for {path}")
    print("[PASS]", len(inputs), "inputs,", archive.stat().st_size, "compressed bytes")
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(EPOCH), FORCE_SOURCE_DATE='1', TZ='UTC')
    for name in ('TEXINPUTS', 'TEXMFOUTPUT', 'BIBINPUTS'):
        env.pop(name, None)
    for i in range(1, 4):
        log = out / f"pass{i}.txt"
        with log.open("wb") as f:
            result = subprocess.run(["pdflatex", "-no-shell-escape", "-halt-on-error",
                                     "-file-line-error", "-interaction=nonstopmode",
                                     "main.tex"], cwd=clean, stdout=f,
                                    stderr=subprocess.STDOUT, env=env)
        if result.returncode:
            raise SystemExit(f"pdfLaTeX failed on pass {i}. See {log}")
    record = log.read_text(errors='replace')
    issues = [l for l in record.splitlines() if re.search(
        r'Warning|Overfull|Underfull|Missing character|^!|undefined references', l, re.I)]
    if issues:
        raise SystemExit("\n".join(issues[:12]) + f"\nInspect {log}")
    pdf = out / "main.pdf"
    (clean / "main.pdf").replace(pdf)
    print("[PASS] Three pdfLaTeX passes. Clean final log.")
    for p in (archive, pdf):
        print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('destination', type=Path, help='new output directory')
    build(cli.parse_args().destination)
