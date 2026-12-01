# Entry program for a make.fun one-line contest.
LINE = "Solana is a global payment network where sending money to anyone costs less than a cent and settles before your coffee cools — no bank, no borders, no waiting."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
