"""Write the one-line slogan entry for the make.fun program harness."""

from pathlib import Path

SLOGAN = "make.fun: build it, beat them, bank it."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SLOGAN + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
