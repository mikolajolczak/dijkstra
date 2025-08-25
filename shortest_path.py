import heapq
from typing import Tuple, List, Optional


class NeighbourPath:
    """
    Represents a connection to a neighboring node with its cost.
    """

    def __init__(self, row_index: int, column_index: int, cost: int):
        """
        Initialize a NeighbourPath object.

        :param row_index: Row index of the neighbor.
        :param column_index: Column index of the neighbor.
        :param cost: Cost to reach the neighbor.
        """
        self.row_index: int = row_index
        self.column_index: int = column_index
        self.cost: int = cost


class Node:
    """
    Represents a node in the graph with its properties and neighbors.
    """

    def __init__(self, row_index: int, column_index: int, value: str):
        """
        Initialize a Node object.

        :param row_index: Row index of the node.
        :param column_index: Column index of the node.
        :param value: Value of the node.
        """
        self.row_index: int = row_index
        self.column_index: int = column_index
        self.value: str = value
        # Distance from the source node, initially infinite
        self.current_distance: float = float('inf')
        self.previous: Node | None = None  # Previous node in the shortest path
        # List of neighboring nodes with costs
        self.neighbours: list[NeighbourPath] = []

    def add_neighbour(self, neighbour: NeighbourPath):
        """
        Add a neighboring node.

        :param neighbour: The neighboring node with its cost.
        """
        self.neighbours.append(neighbour)

    def __lt__(self, other: "Node") -> bool:
        """
        Compare nodes based on their current distance.

        :param other: Another Node object.
        :return: True if the current node's distance is less.
        """
        return self.current_distance < other.current_distance


def calculate_node_cost(board: list[list[str]], source_row: int, source_column: int, destination_row: int, destination_column: int) -> int:
    """
    Calculate the cost of moving between two nodes.

    :param board: 2D grid representing the board.
    :param source_row: Row index of the source node.
    :param source_column: Column index of the source node.
    :param destination_row: Row index of the destination node.
    :param destination_column: Column index of the destination node.
    :return: The cost of the move, or 0 if the move is invalid.
    """
    if board[source_row][source_column] == 'J' or board[destination_row][destination_column] == 'J' or \
            board[destination_row][destination_column] == 'X':
        return 0
    return int(board[destination_row][destination_column])


class Dijkstra:
    """
    Implementation of Dijkstra's algorithm for finding the shortest path in a graph.
    """

    def __init__(self, board: list[list[str]]):
        """
        Initialize the Dijkstra algorithm.

        :param board: 2D grid representing the board.
        """
        self.row_length: int = len(board)    # Number of rows in the board
        # Number of columns in the board
        self.column_length: int = len(board[0])
        self.graph: list[list[Node]] = self.create_graph(
            board)  # Graph representation of the board
        # Source and destination nodes
        self.source_node, self.destination_node = self.find_source_and_destination()

    def create_graph(self, board: list[list[str]]) -> list[list[Node]]:
        """
        Create a graph representation of the board.

        :param board: 2D grid representing the board.
        :return: 2D list of Node objects.
        """
        graph = [[Node(row_index, column_index, board[row_index][column_index]) for column_index in
                  range(self.column_length)] for row_index in range(self.row_length)]
        for node_list in graph:
            for node in node_list:
                # Populate each node's neighbors
                self.find_neighbors(board, node)
        return graph

    def find_neighbors(self, board: list[list[str]], current_node: Node) -> None:
        """
        Find and add valid neighbors for a node.

        :param board: 2D grid representing the board.
        :param current_node: Current Node object.
        """
        offsets = [(1, 0), (-1, 0), (0, 1), (0, -1)
                   ]  # Possible movement offsets: down, up, right, left
        for offset_row, offset_column in offsets:
            relative_row = current_node.row_index + offset_row
            relative_column = current_node.column_index + offset_column
            if self.is_out_of_bounds(relative_row, relative_column):
                continue  # Skip invalid positions
            cost = calculate_node_cost(
                board, current_node.row_index, current_node.column_index, relative_row, relative_column)
            current_node.add_neighbour(NeighbourPath(
                relative_row, relative_column, cost))

    def is_out_of_bounds(self, row: int, column: int) -> bool:
        """
        Check if a position is out of the board's bounds.

        :param row: Row index.
        :param column: Column index.
        :return: True if the position is out of bounds, otherwise False.
        """
        return row < 0 or row >= self.row_length or column < 0 or column >= self.column_length

    def find_source_and_destination(self) -> tuple[Node, Node]:
        """
        Identify the source and destination nodes in the graph.

        :return: A tuple containing the source and destination nodes.
        """
        found_nodes = []
        for row in range(self.row_length):
            for column in range(self.column_length):
                if self.graph[row][column].value == "X":
                    found_nodes.append(self.graph[row][column])
        # Assumes exactly two 'X' nodes exist
        return found_nodes[0], found_nodes[1]

    def find_shortest_path(self) -> Optional[Tuple[List[Tuple[int, int]], float]]:
        """
        Compute the shortest path from the source to the destination.

        :return: A tuple containing the path and its total cost.
        """
        pq = []  # Priority queue to hold nodes to explore
        heapq.heappush(pq, self.source_node)
        self.source_node.current_distance = 0

        while pq:
            # Get node with the smallest distance
            current_node = heapq.heappop(pq)
            for neighbour in current_node.neighbours:
                neighbour_node = self.graph[neighbour.row_index][neighbour.column_index]
                new_distance = current_node.current_distance + neighbour.cost
                if new_distance < neighbour_node.current_distance:
                    neighbour_node.current_distance = new_distance
                    neighbour_node.previous = current_node
                    heapq.heappush(pq, neighbour_node)

            if current_node == self.destination_node:
                path = []
                while current_node:
                    path.append((current_node.row_index,
                                current_node.column_index))
                    current_node = current_node.previous
                return path, self.destination_node.current_distance  # Reverse the path
        return None

    def print_result(self, path: list[tuple[int, int]], total_cost: float) -> None:
        """
        Display the shortest path and its total cost.

        :param path: List of coordinates representing the path.
        :param total_cost: Total cost of the path.
        """
        print('Total cost:', total_cost)
        print("Shortest path:", path)
        result_grid = [
            [' '] * self.column_length for _ in range(self.row_length)]
        for row, column in path:
            result_grid[row][column] = self.graph[row][column].value

        for row in result_grid:
            print(" ".join(row))
