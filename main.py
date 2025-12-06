import pandas as pd


def main():
    # Load dataset
    df = pd.read_csv("data/iris.csv")

    # Basic inspection
    print("First 5 rows:")
    print(df.head(), end="\n\n")

    print("Dataset info:")
    print(df.info(), end="\n\n")

    print("Basic statistics:")
    print(df.describe())


if __name__ == "__main__":
    main()
