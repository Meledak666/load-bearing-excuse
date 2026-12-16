import os

TEXT = (
    "At 01:40 I routed broken checkouts through Dewi's whitelisted merchant account, just for that night; "
    "14 months on, Dewi is 9,312 shops, and deleting her deletes them all."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
