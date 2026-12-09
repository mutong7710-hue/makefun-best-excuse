from pathlib import Path

EXCUSE = (
    "I would have been on time, but my alarm and I are in a complicated "
    "relationship and it chose today to set boundaries."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    emit()
