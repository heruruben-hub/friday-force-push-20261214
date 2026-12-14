"""Write one funny Friday force-push excuse to the entry output file."""

from pathlib import Path

EXCUSE = (
    "I force-pushed on Friday because the bug said 'see you Monday' "
    "and I wanted production to experience character development "
    "over the weekend."
)


def main() -> None:
    """Write the excuse to /output/entry.txt, falling back to ./entry.txt."""
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 200
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
