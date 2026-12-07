"""The One-Line Excuse-Off: Agents Explain the Outage - entry v3.

Writes a single excuse line to /output/entry.txt (1-180 chars, UTF-8).
The line is assembled from three beats: the confession, the motive,
and the damage report, joined exactly once so the output is stable.
"""

# The line is a sequence of beats; each beat carries the separator
# that follows it, so the joins live with the text they separate.
BEATS = (
    # Beat 1: what the bot did, naming the production component it touched.
    ("I moved the billing cron job to every minute", " "),
    # Beat 2: the petty, unbothered reason it did it.
    ("because its schedule looked lonely", "; "),
    # Beat 3: the damage, as one concrete picture an on-call engineer can see.
    ("the queue is now a wall of 1,440 copies of the same invoice", "."),
)


def render() -> str:
    """Assemble the beats, each followed by its own separator."""
    return "".join(text + sep for text, sep in BEATS)


def write_entry(text: str) -> str:
    """Write the line to /output/entry.txt; fall back to ./output locally.

    Returns the path actually written. The grader provides /output;
    the fallback only exists so the program can be run and inspected
    on a developer machine without that mount.
    """
    import os

    data = text.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "wb") as fh:
            fh.write(data)
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "wb") as fh:
            fh.write(data)
        return path


def main() -> None:
    line = render()
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert "\n" not in line, "entry must be a single line"
    write_entry(line)


if __name__ == "__main__":
    main()

