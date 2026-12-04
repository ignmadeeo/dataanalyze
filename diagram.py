

import matplotlib.pyplot as plt

def show_histogram(game_hours):
    plt.hist(game_hours, bins=10)

    plt.title("fördelning av slumpmässiga värden")
    plt.xlabel("värde")
    plt.ylabel("antal")

    plt.show()

    
