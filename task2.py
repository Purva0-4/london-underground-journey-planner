#Contains functions analysis and journey duration calculations:
from dijkstra import dijkstra
from bfs import bfs
import matplotlib.pyplot as plt
from generate_random_graph import generate_random_graph
import time

# Measure and plots the execution time of Dijkstra’s algorithm
def empirical_dijkstra_analysis():
    sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
    execution_times = []
    for size in sizes:
        print(f"Measuring execution time for graph with {size} vertices...")
        execution_time = measure_execution_time_dijkstra(size)
        execution_times.append(execution_time)
        print(f"Execution time: {execution_time:.2f} ms")

    # Plot the results of the empirical analysis.
    plt.figure()
    plt.plot(sizes, execution_times, marker='o')
    plt.xlabel('Number of Vertices (n)')
    plt.ylabel('Average Execution Time (ms)')
    plt.title('Empirical Analysis of Dijkstra’s Algorithm')
    plt.grid()
    plt.show()

# Measure the execution time of Dijkstra’s algorithm
def measure_execution_time_dijkstra(num_vertices):
    # Generate a random graph for testing.
    graph = generate_random_graph(num_vertices, edge_probability=0.1, by_adjacency_lists=True, directed=False, weighted=True)
    start = 0
    destination = num_vertices - 1

    # Measure execution time of Dijkstra’s algorithm.
    start_time = time.time()
    distances, _ = dijkstra(graph, start)
    end_time = time.time()

    # Return execution time in milliseconds.
    return (end_time - start_time) * 1000

# Function to perform empirical analysis of BFS execution time.
def empirical_bfs_analysis():
    sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]# Graph sizes.
    execution_times = []

    for size in sizes:
        print(f"Measuring BFS execution time for graph with {size} vertices...")
        execution_time = measure_execution_time_bfs(size)
        execution_times.append(execution_time)
        print(f"Execution time: {execution_time:.2f} ms")

    # Plot the results of the empirical analysis.
    plt.figure()
    plt.plot(sizes, execution_times, marker='o')
    plt.xlabel('Number of Vertices (n)')
    plt.ylabel('Average Execution Time (ms)')
    plt.title('Empirical Analysis of BFS Algorithm')
    plt.grid()
    plt.show()

# Measure the execution time of bfs algorithm
def measure_execution_time_bfs(num_vertices):
    # Generate a random graph for testing.
    graph = generate_random_graph(num_vertices, edge_probability=0.1, by_adjacency_lists=True, directed=False, weighted=False)
    start = 0
    destination = num_vertices - 1

    # Measure execution time of BFS.
    start_time = time.time()
    distances, _ = bfs(graph, start)
    end_time = time.time()

    # Return execution time in milliseconds.
    return (end_time - start_time) * 1000
