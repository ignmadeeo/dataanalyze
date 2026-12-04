import matplotlib.pyplot as plt

def show_histogram(game_hours):
    plt.hist(game_hours, bins=10)

    plt.title("speltimmar")
    plt.xlabel("Antal timmar")
    plt.ylabel("Antal personer")

    plt.show() #
