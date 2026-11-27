#Handles data import and filtering:
import pandas as pd
import matplotlib.pyplot as plt
from adjacency_list_graph import AdjacencyListGraph
from dijkstra import dijkstra
from bfs import bfs
from print_path import print_path

################################################################################################
#this sections contains functions that manipulates the provided data

# Function to import and filter data from the london underground excel file.
def import_data(filename):
    # Read data from the specified Excel file.
    df = pd.read_excel(filename, sheet_name='Sheet1')
    # Rename columns for clarity.
    df.columns = ['Tube Line', 'Station A', 'Station B', 'Journey Time (minutes)']
    # Drop rows with missing values in relevant columns.
    filtered_data = df.dropna(subset=['Tube Line', 'Station A', 'Station B', 'Journey Time (minutes)']).copy()
    # Convert the 'Journey Time (minutes)' column to integers.
    filtered_data['Journey Time (minutes)'] = filtered_data['Journey Time (minutes)'].astype(int)
    return filtered_data

# Display full DataFrame without truncation
def display_filtered_data(data):
    # Set pandas options to display all rows and columns for better visibility.
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.expand_frame_repr', False)
    print("Filtered Data (Full Display):")
    print(data)
    # Reset pandas options to default after display.
    pd.reset_option('display.max_rows')
    pd.reset_option('display.max_columns')
    pd.reset_option('display.width')
    pd.reset_option('display.expand_frame_repr')

################################################################################################

################################################################################################
#this sections contains functions that runs task 3a

# Build the graph using the filtered london underground excel file.
def build_graph_from_filtered_data_minutes(data):
    # Create a list of unique stations from both 'Station A' and 'Station B'.
    stations = list(set(data['Station A']).union(set(data['Station B'])))
    # Create a dictionary to map station names to indices.
    station_index = {name: index for index, name in enumerate(stations)}
    card_V = len(stations) # Number of vertices (stations).

    # Initialize an adjacency list graph with the given number of vertices.
    graph = AdjacencyListGraph(card_V, directed=False, weighted=True)
    added_edges = set() # Track added edges to avoid duplicates.

    # Iterate through each row to add edges to the graph.
    for _, row in data.iterrows():
        u = station_index[row['Station A']]
        v = station_index[row['Station B']]
        weight = row['Journey Time (minutes)']

        # Add edge if it hasn't been added before.
        if (u, v) not in added_edges and (v, u) not in added_edges:
            graph.insert_edge(u, v, weight)
            added_edges.add((u, v))
            added_edges.add((v, u))

    return graph, station_index

# calculate the journey durations between all pairs of stations
def calculate_journey_durations_minutes(graph, station_index):
    journey_durations = []
    station_names = {index: name for name, index in station_index.items()}

    for start in range(graph.get_card_V()):
        distances, _ = dijkstra(graph, start)
        for destination in range(graph.get_card_V()):
            if start != destination and distances[destination] != float('inf'):
                journey_durations.append(distances[destination])

    return journey_durations

#Function to plot a histogram of journey durations based on minutes
def plot_histogram_minutes(journey_durations):
    plt.figure()
    plt.hist(journey_durations, bins=30, edgecolor='black')
    plt.xlabel('Journey Duration (minutes)')
    plt.ylabel('Frequency')
    plt.title('Histogram of Journey Durations (in Minutes)')
    plt.grid()
    plt.show()

# Find the longest journey by the number of minutes and its path
def find_longest_journey_minutes(graph, station_index):
    longest_duration = 0
    longest_path = None
    station_names = {index: name for name, index in station_index.items()}

    for start in range(graph.get_card_V()):
        distances, previous_nodes = dijkstra(graph, start)
        for destination in range(graph.get_card_V()):
            # Skip if there is no valid path (infinite distance)
            if start != destination and distances[destination] < float('inf') and distances[destination] > longest_duration:
                longest_duration = distances[destination]
                longest_path = (start, destination, distances[destination], previous_nodes)

    if longest_path is None:
        print("No valid longest journey found.")
        return

    # Reconstruct the longest path
    start, destination, duration, previous_nodes = longest_path
    mapping_func = lambda x: station_names[x]
    path = print_path(previous_nodes, start, destination, mapping_func)

    if path is None:
        print("No path found for the longest journey.")
    else:
        print(f"Longest journey duration: {duration} minutes")
        print("Path:", " -> ".join(path))

################################################################################################

################################################################################################
#this sections contains functions that run 3b

# Build an adjacency list graph based on the number of stops.
def build_graph_from_filtered_data_stops(data):
    # Create a list of unique stations from both 'Station A' and 'Station B'.
    stations = list(set(data['Station A']).union(set(data['Station B'])))
    # Create a dictionary to map station names to indices.
    station_index = {name: index for index, name in enumerate(stations)}
    card_V = len(stations)  # Number of vertices (stations).

    # Initialize an adjacency list graph with the given number of vertices.
    graph = AdjacencyListGraph(card_V, directed=False, weighted=False)
    added_edges = set()  # Track added edges to avoid duplicates.

    # Iterate through each row to add edges to the graph.
    for _, row in data.iterrows():
        u = station_index[row['Station A']]
        v = station_index[row['Station B']]

        # Add edge if it hasn't been added before.
        if (u, v) not in added_edges and (v, u) not in added_edges:
            graph.insert_edge(u, v)
            added_edges.add((u, v))
            added_edges.add((v, u))

    return graph, station_index

# calculate the journey durations between all pairs of stations
def calculate_journey_durations_stops(graph, station_index):
    journey_durations = []

    for start in range(graph.get_card_V()):
        distances, _ = bfs(graph, start)
        for destination in range(graph.get_card_V()):
            if start != destination and distances[destination] != float('inf'):
                journey_durations.append(distances[destination])

    return journey_durations

# Function to plot a histogram of journey durations based on the number of stops.
def plot_histogram_stops(journey_durations):
    plt.figure()
    plt.hist(journey_durations, bins=30, edgecolor='black')
    plt.xlabel('Number of Stops')
    plt.ylabel('Frequency')
    plt.title('Histogram of Journey Durations (by Number of Stops)')
    plt.grid()
    plt.show()

# Function to find the longest journey by the number of stops and its path
def find_longest_journey_stops(graph, station_index):
    longest_stops = 0
    longest_path = None
    station_names = {index: name for name, index in station_index.items()}

    for start in range(graph.get_card_V()):
        distances, previous_nodes = bfs(graph, start)
        for destination in range(graph.get_card_V()):
            if start != destination and distances[destination] < float('inf'):
                path = print_path(previous_nodes, start, destination, lambda x: station_names[x])
                if path is not None and distances[destination] > longest_stops:
                    longest_stops = distances[destination]
                    longest_path = (start, destination, distances[destination], previous_nodes)

    if longest_path is None:
        print("No valid longest journey found.")
        return

    # Reconstruct the longest path
    start, destination, stops, previous_nodes = longest_path
    mapping_func = lambda x: station_names[x]
    path = print_path(previous_nodes, start, destination, mapping_func)

    if path is None:
        print("No path found for the longest journey.")
    else:
        print(f"Longest journey by number of stops: {stops} stops")
        print("Path:", " -> ".join(path))



################################################################################################