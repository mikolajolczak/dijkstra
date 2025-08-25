from shortest_path import Dijkstra
import sys

if __name__ == '__main__':
    def run_board(name: str) -> None:
        """
        Run the Dijkstra algorithm on a board loaded from a file.

        :param name: The name of the file containing the board.
        """
        matrix = []
        with open(name, "r") as file:
            for line in file:
                matrix.append(list(line.strip()))

        graf = Dijkstra(matrix)
        shortest_path, total_cost = graf.find_shortest_path()
        graf.print_result(shortest_path, total_cost)

    for filename in sys.argv[1:]:
        run_board(filename)
