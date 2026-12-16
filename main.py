"""The Snooze Excuse: writes the line to /output/entry.txt."""
import pathlib

TEXT = "I hit snooze at 6:40. Greg joined the standup from the gym. I joined from the duvet. He noticed the ceiling."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
