import os

LINE = (
    "ETH climbs tomorrow: spot ETF inflows turn positive again after the "
    "sell-off and push price through $1,480 toward $1,520; this call is "
    "dead if ETH prints below $1,395."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
