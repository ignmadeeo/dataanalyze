

import matplotlib.pyplot as plt

def show_histogram(data):
    plt.hist(data, bins=10)

    plt.title("fördelning av slumpmässiga värden")
    plt.xlabel("värde")
    plt.ylabel("antal")

    plt.show()
