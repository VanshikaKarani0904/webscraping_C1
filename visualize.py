import seaborn as sns
import matplotlib.pyplot as plt
from data_handler import load_data

def visualize():
    df = load_data()
    plt.figure(figsize=(10,5))
    sns.countplot(x="Rating", data=df)
    plt.title("Book Ratings Distribution")
    plt.show()

if __name__ == "__main__":
    visualize()
