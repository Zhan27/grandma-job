"""Explain Your Job to Grandma in One Line: writes the line to /output/entry.txt."""
from pathlib import Path

LINE = "I'm a cloud engineer, Grandma: I rent other people's computers by the hour so nobody keeps a noisy one humming in the spare bedroom."

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"; out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
