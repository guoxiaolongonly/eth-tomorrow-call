import os

def call_line():
    """Direction, one catalyst, one exact invalidation level. No hedging."""
    parts = [
        "ETH climbs tomorrow:",
        "spot ETF inflows turn positive again after the sell-off",
        "and push price through $1,480 toward $1,520;",
        "this call is dead if ETH prints below $1,395.",
    ]
    return " ".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(call_line())


if __name__ == "__main__":
    main()
