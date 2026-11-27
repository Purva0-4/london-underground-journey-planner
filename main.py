#main script with a text based user interface
from task1 import create_sample_graph, find_shortest_path_dijkstra, find_shortest_path_bfs
from task2 import empirical_dijkstra_analysis, empirical_bfs_analysis
from task3 import import_data, display_filtered_data, build_graph_from_filtered_data_minutes, calculate_journey_durations_minutes, plot_histogram_minutes, find_longest_journey_minutes, build_graph_from_filtered_data_stops, calculate_journey_durations_stops, plot_histogram_stops, find_longest_journey_stops
#imported function from other files

# Main function with user selection
if __name__ == "__main__":
    while True:
        print("Select an option:")
        print("1. Show sample data and find shortest path (Task 1a/2a)")
        print("2. Measure execution time of Dijkstra’s and bfs algorithm (Task 1b/2b)")
        print("3. Analyze data, plot histogram, and find longest journey (Task 3a/3b)")
        print("4. Exit program")
        choice = input("Enter your choice (1, 2, 3, or 4): ")

        if choice == "1":
            #preform the task for 1a
            graph = create_sample_graph()
            start_station = 0  # A
            destination_station = 4  # E
            find_shortest_path_dijkstra(graph, start_station, destination_station)
            find_shortest_path_bfs(graph, start_station, destination_station)
        elif choice == "2":
            #preform task for 1b
            empirical_dijkstra_analysis()
            empirical_bfs_analysis()
        elif choice == "3":

            filename = 'London Underground data.xlsx'

            # preform task for 3a
            filtered_data = import_data(filename)
            display_filtered_data(filtered_data)
            graph, station_index = build_graph_from_filtered_data_minutes(filtered_data)
            journey_durations = calculate_journey_durations_minutes(graph, station_index)
            plot_histogram_minutes(journey_durations)
            find_longest_journey_minutes(graph, station_index)

            # preform task for 3b
            filtered_data = import_data(filename)
            display_filtered_data(filtered_data)
            graph, station_index = build_graph_from_filtered_data_stops(filtered_data)
            journey_durations = calculate_journey_durations_stops(graph, station_index)
            plot_histogram_stops(journey_durations)
            find_longest_journey_stops(graph, station_index)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

