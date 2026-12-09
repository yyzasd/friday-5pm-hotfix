import os

TEXT = "fix(auth): stop sessions expiring at login after TTL change; deployed Friday 5pm, on call till Monday"


def main() -> None:
    out = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
