# London Underground Journey Planner

A command line tool that finds the quickest route and the fewest stops between London Underground stations. It also compares how fast the algorithms run and analyses journey times across the whole network.

Built in November 2024 as Year 2 coursework (COMP1828) at the University of Greenwich.

## Features

**1. Shortest path on a sample network (Task 1a/2a)**
- Uses Dijkstra's algorithm to find the quickest journey in minutes
- Uses breadth-first search (BFS) to find the route with the fewest stops
- Prints the total time or number of stops and the full route

**2. Algorithm performance (Task 1b/2b)**
- Times Dijkstra's algorithm and BFS on random graphs from 100 to 1,000 stations
- Plots execution time against network size

**3. Real Underground data (Task 3a/3b)**
- Imports Tube line and station-to-station journey times from Excel with pandas and cleans the data
- Builds one graph weighted by minutes and one by number of stops
- Calculates the journey between every pair of stations and plots the results as histograms
- Finds the longest journey in the network, by time and by stops

## Project structure

| File | What it does |
|---|---|
| `main.py` | Text menu that runs each task |
| `task1.py` | Sample graph and shortest path with Dijkstra and BFS |
| `task2.py` | Timing experiments and plots |
| `task3.py` | Data import, graph building, histograms and longest journey |

## Running it

This project builds on the graph and algorithm library provided by the module (`adjacency_list_graph`, `dijkstra`, `bfs`, `print_path` and `generate_random_graph`). That library and the module's Underground dataset are not mine, so they are not included here. To run the program you need both in the same folder as these files. The data file is `London Underground data.xlsx`, with columns for Tube line, station A, station B and journey time in minutes.

```bash
pip install -r requirements.txt
python main.py
```

## Tools and concepts

Python, pandas, matplotlib, graph algorithms (Dijkstra's algorithm and breadth-first search), weighted and unweighted graphs, empirical performance analysis and data cleaning.

## What I learned

Using the same network data for two questions, quickest route and fewest stops, showed me how the right algorithm depends on what you measure. Weighted edges need Dijkstra, while BFS is enough when every hop counts the same. Timing both on growing graphs turned the theory about complexity into something I could see in a chart.
