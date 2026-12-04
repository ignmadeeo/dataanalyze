from data import create_data
from diagram import show_histogram
from game_statistics import calculate_statistics

gaming_data = create_data()

print("Antal personer:", len(gaming_data))

mean, median, mode = calculate_statistics(gaming_data)

print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)

show_histogram(gaming_data)