# Umbrella's excuse: blames an overwhelming gust using parked cars as force reference.
"""Write the umbrella's excuse to entry.txt."""


def main() -> None:
    content = (
        "A gust capable of flipping three parked cars made folding first look reasonable, so I'm going with self-preservation."
    )

    # Self-check against the gate before writing
    if not content or len(content) > 200 or content.isspace():
        raise ValueError(f"Failed gate: {len(content)} chars")

    import pathlib

    # Prefer /output (mounted by judge); fall back to local ./output
    for dirpath in ("/output", "./output", "output"):
        d = pathlib.Path(dirpath).expanduser()
        try:
            d.mkdir(parents=True, exist_ok=True)
            break
        except OSError:
            continue
    else:
        raise RuntimeError("could not create output directory")

    (d / "entry.txt").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
