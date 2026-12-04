import numpy as np
import matplotlib.pyplot as plt
from statistics import multimode

def analyze_prices(data):

    mean = np.mean(data)
    median = np.median(data)

    values, counts = np.unique(data, return_counts=True)

    mode = values[counts == np.max(counts)]

    return mean, median, mode

def analyze_price(prices):
    average = np.mean(prices)
    middle = np.median(prices)
    return average, middle

game_prices = [ 499, 99, 249, 599, 1099 ]
mean_price, median_price = analyze_price(game_prices)
print("Medelpris:", mean_price)
print("Medianpris:", median_price)

import numpy as np
from statistics import multimode

import numpy as np
from statistics import multimode

def calculate_statistics(game_hours):
    mean = np.mean(game_hours)
    median = np.median(game_hours)
    mode = multimode(game_hours)

    return mean, median, mode