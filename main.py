"""Day-three status update: one deadpan sentence to /output/entry.txt."""
import os

LINE = (
    "Day 3: the 5-minute task now has a legacy system, 47 subtasks, "
    "and a status meeting; migration ETA remains 5 minutes."
)


def main():
    assert len(LINE) <= 160, "status update must fit in 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
