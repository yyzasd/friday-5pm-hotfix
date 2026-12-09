import os

LINE = (
    "fix(auth): stop sessions expiring after TTL change; "
    "deployed Friday 5pm, on call till Monday"
)


def write_entry() -> str:
    if not 1 <= len(LINE) <= 100:
        raise ValueError("line outside the 1-100 character gate")
    folder = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)
    return os.path.abspath(target)


if __name__ == "__main__":
    write_entry()
