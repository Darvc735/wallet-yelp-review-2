from pathlib import Path

ENTRY = "★★☆☆☆ — He taps me for coffee he can't afford, subscriptions he forgot, and 'investments' at 2 a.m. I am not a wallet, I am a witness."

def write_entry() -> None:
    """Write the one-line entry to each output location available."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    write_entry()
