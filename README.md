​This project uses Tkinter for the user interface to take input and Pygame to visualize the results.
​How it works:
​It creates a grid where '1s' are walls (black) and '0s' are paths (white).
​It uses a DFS (Depth First Search) algorithm to find a path through the grid.
​If a path exists, it highlights it in blue.
​Technical Logic:
The core logic is handled by a path function that uses recursion to search for a valid route and returns True or False.
