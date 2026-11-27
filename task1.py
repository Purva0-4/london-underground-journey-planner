# Contains functions related to graph creation and manipulation
from adjacency_list_graph import AdjacencyListGraph
from dijkstra import dijkstra
from bfs import bfs
from print_path import print_path

# Create a sample graph for testing
def create_sample_graph():
    card_V = 5
    graph = AdjacencyListGraph(card_V, directed=False, weighted=True)
    graph.insert_edge(0, 1, 1)
    graph.insert_edge(0, 2, 5)
    graph.insert_edge(0, 3, 3)
    graph.insert_edge(1, 2, 1)
    graph.insert_edge(1, 4, 5)
    graph.insert_edge(2, 3, 2)
    graph.insert_edge(2, 4, 3)
    graph.insert_edge(3, 4, 3)
    return graph

# Find the shortest path using Dijkstra’s algorithm
def find_shortest_path_dijkstra(graph, start, destination):
    # Run Dijkstra’s algorithm to find the shortest path.
    distances, previous_nodes = dijkstra(graph, start)
    # Define a mapping function to convert indices to station names (A, B, C, etc.).
    mapping_func = lambda x: chr(ord('A') + x)
    # Print the minimum number of minutes.
    print(f"Total travel time from {mapping_func(start)} to {mapping_func(destination)}: {distances[destination]} minutes")
    # Print the path using the print_path function.
    path = print_path(previous_nodes, start, destination, mapping_func)
    if path is None:
        print("No path found.")
    else:
        print("Path:", " -> ".join(path))

# Find the shortest path based on the number of stops using BFS.
def find_shortest_path_bfs(graph, start, destination):
    # Run BFS algorithm to find the shortest path.
    distances, previous_nodes = bfs(graph, start)
    # Define a mapping function to convert indices to station names (A, B, C, etc.).
    mapping_func = lambda x: chr(ord('A') + x)
    # Print the minimum number of stops.
    print(f"Minimum number of stops from {mapping_func(start)} to {mapping_func(destination)}: {distances[destination]} stops")
    # Print the path using the print_path function.
    path = print_path(previous_nodes, start, destination, mapping_func)
    if path is None:
        print("No path found.")
    else:
        print("Path:", " -> ".join(path))