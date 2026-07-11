import matplotlib.pyplot as plt
import pandas as pd


def generate_chart(csv_file):

    df = pd.read_csv(csv_file)

    counts = df["Winner"].value_counts()

    plt.figure(figsize=(6,4))

    counts.plot(kind="bar")

    plt.title("Winner Distribution")

    plt.tight_layout()

    plt.savefig("reports/charts.png")

    plt.close()