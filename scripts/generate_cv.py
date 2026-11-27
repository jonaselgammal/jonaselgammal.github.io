"""Build the academic CV from its maintained LaTeX source."""
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "documents/cv/academic"
OUTPUT = ROOT / "assets/files/CV_jonas_el_gammal.pdf"

def main():
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=PROJECT, check=True)
    shutil.copy2(PROJECT / "main.pdf", OUTPUT)
    print(OUTPUT)

if __name__ == "__main__":
    main()
