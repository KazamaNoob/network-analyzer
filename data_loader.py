"""
Data Loader for Network Analyzer

Provides utilities to load network data from various file formats:
- CSV edge lists
- JSON format
- Sample dataset generation

Author: Parikshit
"""

import csv
import json
from network_analyzer import NetworkAnalyzer


class DataLoader:
    """
    Utility class for loading network data from different file formats.

    Supports:
    - CSV edge lists (with or without headers)
    - JSON format
    - Sample dataset generation for testing
    """

    @staticmethod
    def from_edge_list(filename, delimiter=",", has_header=True):
        """
        Load network from a CSV/TSV edge list file.

        Expected format:
            node1,node2,weight  (if has_header=True, first line is skipped)
            0,1,1.0
            1,2,1.5
            2,0,1.0

        Args:
            filename: Path to the edge list file
            delimiter: Column separator (default: ',')
            has_header: Whether first line is a header row (default: True)

        Returns:
            NetworkAnalyzer object with loaded edges
        """
        analyzer = NetworkAnalyzer()

        with open(filename, "r") as csvfile:
            reader = csv.reader(csvfile, delimiter=delimiter)

            # Skip header if present
            if has_header:
                next(reader)

            # Read edges
            for line in reader:
                if len(line) >= 2:
                    node1 = int(line[0])
                    node2 = int(line[1])
                    # Weight is optional (defaults to 1.0)
                    weight = float(line[2]) if len(line) >= 3 else 1.0
                    analyzer.add_edge(node1, node2, weight)

        return analyzer

    @staticmethod
    def from_json(filename):
        """
        Load network from a JSON file.

        Expected format:
            {
                "edges": [
                    [node1, node2, weight],
                    [node1, node3, weight],
                    ...
                ]
            }

        Args:
            filename: Path to the JSON file

        Returns:
            NetworkAnalyzer object with loaded edges
        """
        analyzer = NetworkAnalyzer()

        with open(filename, "r") as jsonfile:
            content = json.load(jsonfile)
            edges = content.get("edges", [])

            for edge in edges:
                if len(edge) >= 2:
                    node1 = int(edge[0])
                    node2 = int(edge[1])
                    # Weight is optional (defaults to 1.0)
                    weight = float(edge[2]) if len(edge) >= 3 else 1.0
                    analyzer.add_edge(node1, node2, weight)

        return analyzer

    @staticmethod
    def create_sample_datasets():
        """
        Create sample network files for testing and demonstration.

        Creates:
        - sample_data.csv: Social network edge list
        - sample_data.json: Same network in JSON format
        """
        # Sample CSV file
        with open("sample_data.csv", "w", newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["node1", "node2", "weight"])  # Header
            writer.writerow([0, 1, 1.0])
            writer.writerow([1, 2, 1.0])
            writer.writerow([3, 4, 1.0])
            writer.writerow([2, 0, 1.0])

        # Sample JSON file (same network)
        with open("sample_data.json", "w") as jsonfile:
            data = {
                "edges": [
                    [0, 1, 1.0],
                    [1, 2, 1.0],
                    [3, 4, 1.0],
                    [2, 0, 1.0],
                ]
            }
            json.dump(data, jsonfile, indent=2)

        print("Sample datasets created: sample_data.csv and sample_data.json")