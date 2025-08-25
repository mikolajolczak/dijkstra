# Dijkstra Pathfinding on a Board

This project implements Dijkstra's algorithm to find the shortest path on a grid-based board. The board can contain obstacles, start and end points, and movement costs.

## Overview

* The board is represented as a 2D list of characters:

  * `'J'` –  no cost cell,
  * `'X'` – start or end point (exactly two `'X'` cells are required),
  * Numbers (`'1'`, `'2'`, …) – cost to enter the cell.
* The algorithm finds the shortest path between the two `'X'` points using Dijkstra's algorithm.
* The output includes:

  * The sequence of coordinates representing the path,
  * The total cost of the path,
  * A visual representation of the path on the board.

---

## Project Structure

```
.
├── shortest_path.py       # Implementation of Dijkstra's algorithm
├── main.py                # Script to run the algorithm on board files
├── test_shortest_path.py  # Unit tests
├── boards/                # Example boards
└── README.md
```

---

## Usage

Run the main script with one or more board files as arguments:

```bash
python main.py board1.txt board2.txt
```

The script will output the shortest path and its total cost for each board.

---

## Board File Format

* Each board file is a text file where each line represents a row.
* Cells are single characters:

  * `J` – joker
  * `X` – start/end point
  * `1-9` – cost of moving into the cell
* Example board (`board1.txt`):

```
J112J
12X21
J141J
12X11
J111J
```

---

## Example

Output for the above board might look like:

```
Total cost: 17
Shortest path: [(7, 6), (7, 7), (6, 7), (5, 7), (5, 6), (4, 6), (4, 5), (3, 5), (3, 4), (2, 4), (2, 3), (2, 2), (1, 2), (0, 2), (0, 1)]
  X 3
    J
    J 8 1
        1 6
          1 2
            1 2
              J
            X 8
```

---

## Unit Tests

Unit tests are implemented using `unittest`. They cover:

* Graph creation from the board
* Neighbor detection
* Source and destination identification
* Shortest path computation
* Node cost calculation
* Out-of-bounds checks

Run tests with:

```bash
python -m unittest shortest_path_test.py
```

---
