import sys

import pandas as pd


def main() -> None:
    print(f"Python {sys.version.split()[0]} | pandas {pd.__version__}")
    print("Ambiente OK")


if __name__ == "__main__":
    main()
