from pathlib import Path


def main() -> None:
    path = Path(__file__).resolve().parent.parent
    print(f"Project root: {path}")
    print("Seeding is not configured yet; add your sample data logic here.")


if __name__ == "__main__":
    main()
