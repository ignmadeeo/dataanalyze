

from data import create_data
from diagram import show_histogram

analyze_data = create_data()

print("hur många värden:", len(analyze_data))
print("första 10 V:", analyze_data[:10])

show_histogram(analyze_data)
