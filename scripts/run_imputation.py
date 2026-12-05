"""Run a path-adapted copy of the historical imputation script in a new directory."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Version_final" / "imputation.py"
DEFAULT_INPUT = ROOT / "Version_final" / "dataE.csv"
OLD = "'/Users/charles/Desktop/Nanterre/2024-2025/s1/Programmation_Avancee/MiniProjet/Version_final/dataE.csv'"
OUTPUTS = ("dataE_Correlation.csv", "dataE_KNN.csv")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output-dir", type=Path, required=True,
                        help="New directory for generated files; must not exist")
    parser.add_argument("--verbose", action="store_true",
                        help="Show historical diagnostics (may contain individual-level data)")
    args = parser.parse_args()
    data = args.input.resolve(strict=True)
    if not data.is_file():
        parser.error("Input must be a file.")
    output = args.output_dir.resolve()
    text = SOURCE.read_text(encoding="utf-8")
    if text.count(OLD) != 2:
        raise RuntimeError("Historical source changed; review its input paths.")
    adapted = text.replace(OLD, repr(data.as_posix()))
    # Exclusive directory creation prevents accidental replacement of archived outputs.
    output.mkdir(parents=False, exist_ok=False)
    with tempfile.TemporaryDirectory(prefix="imputation-") as work:
        script = Path(work) / "imputation.py"
        script.write_text(adapted, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(script)],
            cwd=output,
            stdout=None if args.verbose else subprocess.DEVNULL,
            stderr=None if args.verbose else subprocess.DEVNULL,
            check=False,
        )
        if result.returncode:
            raise SystemExit(
                "Historical script failed; inspect your local data and package versions. "
                "The output directory may contain partial results. "
                "Use --verbose with a NEW output directory only in a private environment."
            )
    for name in OUTPUTS:
        if not (output / name).is_file():
            raise RuntimeError(f"Expected output not generated: {name}")
    print(f"Generated two CSV files in {output}")


if __name__ == "__main__":
    main()
