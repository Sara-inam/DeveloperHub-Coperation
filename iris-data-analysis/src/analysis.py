import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Create images folder if not exists
os.makedirs("images", exist_ok=True)

def load_data():
    df = sns.load_dataset("iris")
    return df

def explore_data(df):
    print("\n Shape:", df.shape)
    print("\n Columns:", df.columns.tolist())
    print("\n First Rows:\n", df.head())

    print("\n Info:")
    print(df.info())

    print("\n Describe:\n", df.describe())

def visualize_data(df):
    # Scatter Plot
    plt.figure()
    sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df)
    plt.title("Sepal vs Petal Length")
    plt.savefig("images/scatter.png")
    plt.show()

    # Histograms
    df.hist(figsize=(10, 8))
    plt.suptitle("Feature Distributions")
    plt.savefig("images/histograms.png")
    plt.show()

    # Boxplot
    plt.figure(figsize=(10,6))
    sns.boxplot(data=df)
    plt.title("Boxplot for Outliers")
    plt.savefig("images/boxplot.png")
    plt.show()

    # Bonus (impressive)
    sns.pairplot(df, hue="species")
    plt.savefig("images/pairplot.png")
    plt.show()

def main():
    df = load_data()
    explore_data(df)
    visualize_data(df)

if __name__ == "__main__":
    main()