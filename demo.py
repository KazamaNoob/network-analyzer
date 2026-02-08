"""
Network Analyzer - Complete Demo
Showcases all features: Analysis + Visualization
"""

from network_analyzer import NetworkAnalyzer
from data_loader import DataLoader
import visualizer



def print_section(title):
    """Print a nice section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def create_demo_network():
    """Create a more interesting network for demo"""
    analyzer = NetworkAnalyzer()

    # Community 1: Tight triangle
    analyzer.add_edge(0, 1)
    analyzer.add_edge(1, 2)
    analyzer.add_edge(2, 0)

    # Community 2: Square
    analyzer.add_edge(3, 4)
    analyzer.add_edge(4, 5)
    analyzer.add_edge(5, 6)
    analyzer.add_edge(6, 3)

    # Bridge connecting communities
    analyzer.add_edge(2, 3)

    # Isolated pair
    analyzer.add_edge(7, 8)

    # One completely isolated node
    analyzer.nodes.add(9)

    return analyzer


def main():
    print_section("NETWORK ANALYZER - COMPLETE DEMO")
    print("Demonstrating graph analysis with DSA concepts:")
    print("  • Union-Find for connected components")
    print("  • Heaps for top-k nodes")
    print("  • BFS for shortest paths")
    print("  • And more!")

    # Create demo network
    print_section("1. BUILDING THE NETWORK")
    analyzer = create_demo_network()
    print(f"✓ Created network with {len(analyzer.nodes)} nodes and {len(analyzer.edges)} edges")

    # Basic statistics
    print_section("2. NETWORK STATISTICS")
    stats = analyzer.get_network_stats()
    print(f"  Nodes:              {stats['num_nodes']}")
    print(f"  Edges:              {stats['num_edges']}")
    print(f"  Components:         {stats['num_components']}")
    print(f"  Largest Component:  {stats['largest_component_size']} nodes")
    print(f"  Average Degree:     {stats['avg_degree']:.2f}")

    # Connected components
    print_section("3. CONNECTED COMPONENTS (Union-Find)")
    components = analyzer.find_connected_components()
    for idx, (root, members) in enumerate(components.items(), 1):
        print(f"  Component {idx}: {sorted(members)} ({len(members)} nodes)")

    # Top nodes
    print_section("4. TOP NODES BY CONNECTIONS (Heap)")
    top_nodes = analyzer.find_top_k_nodes(5)
    for rank, (node, degree) in enumerate(top_nodes, 1):
        print(f"  #{rank} - Node {node}: {degree} connections")

    # Clustering coefficients
    print_section("5. CLUSTERING COEFFICIENTS")
    print("  (How connected are each node's neighbors?)")
    for node in sorted(list(analyzer.nodes)[:7]):  # First 7 nodes
        coeff = analyzer.calculate_clustering_coefficient(node)
        bar = "█" * int(coeff * 20)
        print(f"  Node {node}: {coeff:.3f} {bar}")

    # Local clusters
    print_section("6. DENSE LOCAL CLUSTERS")
    clusters = analyzer.detect_local_clusters(min_connections=2)
    if clusters:
        for idx, cluster in enumerate(clusters, 1):
            print(f"  Cluster {idx}: {sorted(cluster)}")
    else:
        print("  No dense clusters found with min_connections=2")

    # Bridges
    print_section("7. CRITICAL BRIDGES")
    print("  (Edges that would disconnect the network if removed)")
    bridges = analyzer.find_bridges()
    if bridges:
        for u, v in bridges:
            print(f"  Bridge: {u} ←→ {v}")
    else:
        print("  No bridges found")

    # Shortest paths
    print_section("8. SHORTEST PATHS (BFS)")
    test_paths = [(0, 6), (1, 5), (0, 8), (7, 9)]
    for start, end in test_paths:
        path = analyzer.get_shortest_path(start, end)
        if path:
            path_str = " → ".join(map(str, path))
            print(f"  {start} to {end}: {path_str} (length: {len(path) - 1})")
        else:
            print(f"  {start} to {end}: No path (different components)")

    # Visualization
    print_section("9. VISUALIZATION")
    print("Opening visualizations...")
    print("\n[Close each window to see the next visualization]\n")

    input("Press Enter to see: Basic Network...")
    visualizer.draw_basic_network(analyzer)

    input("Press Enter to see: Connected Components...")
    visualizer.draw_network_with_components(analyzer)

    input("Press Enter to see: Bridges Highlighted...")
    visualizer.draw_network_with_bridges(analyzer)

    input("Press Enter to see: Shortest Path (0 to 6)...")
    visualizer.draw_network_with_path(analyzer, 0, 6)

    input("Press Enter to see: Node Importance...")
    visualizer.draw_network_with_node_importance(analyzer)

    print_section("DEMO COMPLETE!")
    print("✓ All features demonstrated successfully!")
    print("\nNext steps:")
    print("  • Try with real datasets (Kaggle, SNAP)")
    print("  • Analyze your own networks")
    print("  • Add more features")
    print("=" * 70)


if __name__ == "__main__":
    main()