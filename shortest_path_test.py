import unittest

from shortest_path import Dijkstra, calculate_node_cost


class TestDijkstra(unittest.TestCase):
    """
    Unit tests for the Dijkstra class and helper functions.
    """

    def setUp(self):
        """
        Set up the test board and initialize the Dijkstra object.
        """
        self.board = [
            ['J', '1', '1', '2', 'J'],
            ['1', '2', 'X', '2', '1'],
            ['J', '0', '4', '1', 'J'],
            ['1', '2', 'X', '1', '1'],
            ['J', '1', '1', '1', 'J']
        ]
        self.dijkstra = Dijkstra(self.board)

    def test_graph_creation(self):
        """
        Test if the graph is correctly created from the board.
        """
        graph = self.dijkstra.graph
        self.assertEqual(len(graph), 5)
        self.assertEqual(len(graph[0]), 5)
        self.assertEqual(graph[1][2].value, 'X')
        self.assertEqual(graph[3][2].value, 'X')
        self.assertEqual(graph[0][0].value, 'J')
        self.assertEqual(graph[0][1].value, '1')

    def test_find_neighbors(self):
        """
        Test if the neighbors of a node are correctly identified.
        """
        node = self.dijkstra.source_node
        neighbors = node.neighbours
        self.assertEqual(len(neighbors), 4)

        expected_neighbors = {
            (1, 1): 2,
            (1, 3): 2,
            (0, 2): 1,
            (2, 2): 4
        }
        for neighbor in neighbors:
            coords = (neighbor.row_index, neighbor.column_index)
            self.assertIn(coords, expected_neighbors)
            self.assertEqual(neighbor.cost, expected_neighbors[coords])

    def test_find_source_and_destination(self):
        """
        Test if the source and destination nodes are correctly identified.
        """
        source, destination = self.dijkstra.find_source_and_destination()
        self.assertEqual((source.row_index, source.column_index), (1, 2))
        self.assertEqual(
            (destination.row_index, destination.column_index), (3, 2))

    def test_shortest_path(self):
        """
        Test if the shortest path is correctly computed.
        """
        path, total_cost = self.dijkstra.find_shortest_path()
        expected_path = [(3, 2), (4, 2), (4, 1), (4, 0),
                         (3, 0), (2, 0), (2, 1), (1, 1), (1, 2)]
        self.assertEqual(path, expected_path)
        self.assertEqual(total_cost, 3)

    def test_calculate_node_cost(self):
        """
        Test the calculate_node_cost function for various scenarios.
        """
        cost = calculate_node_cost(self.board, 0, 0, 0, 1)
        self.assertEqual(cost, 0)

        cost = calculate_node_cost(self.board, 1, 0, 0, 0)
        self.assertEqual(cost, 0)

        cost = calculate_node_cost(self.board, 0, 1, 0, 2)
        self.assertEqual(cost, 1)

        cost = calculate_node_cost(self.board, 1, 2, 2, 2)
        self.assertEqual(cost, 4)

    def test_out_of_bounds(self):
        """
        Test the is_out_of_bounds function for various cases.
        """
        self.assertTrue(self.dijkstra.is_out_of_bounds(-1, 0))
        self.assertTrue(self.dijkstra.is_out_of_bounds(5, 0))
        self.assertFalse(self.dijkstra.is_out_of_bounds(0, 0))
        self.assertFalse(self.dijkstra.is_out_of_bounds(4, 4))


if __name__ == '__main__':
    unittest.main()
