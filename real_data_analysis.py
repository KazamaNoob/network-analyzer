"""
Real Network Analysis: Zachary's Karate Club
A famous social network from a university karate club study (1977)
"""

from network_analyzer import NetworkAnalyzer
import visualizer
import networkx as nx


def load_karate_club():
    """Load the famous Karate Club dataset"""
    # NetworkX has it built-in
    G = nx.karate_club_graph()

    # Convert to our NetworkAnalyzer format
    analyzer = NetworkAnalyzer()

    for edge in G.edges():
        analyzer.add_edge(edge[0], edge[1])

    return analyzer, G


def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def analyze_karate_club():
    print_section("ZACHARY'S KARATE CLUB NETWORK ANALYSIS")
    print("Dataset: Social network from a university karate club (1977)")
    print("Nodes: Club members | Edges: Friendships")

    # Load data
    print("\nLoading dataset...")
    analyzer, G = load_karate_club()
    print(f"✓ Loaded {len(analyzer.nodes)} members with {len(analyzer.edges)} friendships")

    # Basic stats
    print_section("1. NETWORK OVERVIEW")
    stats = analyzer.get_network_stats()
    print(f"  Total Members:        {stats['num_nodes']}")
    print(f"  Total Friendships:    {stats['num_edges']}")
    print(f"  Components:           {stats['num_components']}")
    print(f"  Average Friends:      {stats['avg_degree']:.2f}")

    # Most connected members
    print_section("2. MOST CONNECTED MEMBERS")
    print("  (The 'popular' people in the club)")
    top_members = analyzer.find_top_k_nodes(5)
    for rank, (member, connections) in enumerate(top_members, 1):
        print(f"  #{rank} - Member {member}: {connections} friends")

    # Clustering
    print_section("3. CLUSTERING ANALYSIS")
    print("  (Do friends of friends know each other?)")
    # Get top 5 by clustering coefficient
    clustering_scores = []
    for node in analyzer.nodes:
        coeff = analyzer.calculate_clustering_coefficient(node)
        clustering_scores.append((node, coeff))

    clustering_scores.sort(key=lambda x: x[1], reverse=True)
    print("\n  Top 5 most clustered members:")
    for rank, (member, coeff) in enumerate(clustering_scores[:5], 1):
        bar = "█" * int(coeff * 30)
        print(f"  #{rank} - Member {member}: {coeff:.3f} {bar}")

    # Communities
    print_section("4. COMMUNITY DETECTION")
    clusters = analyzer.detect_local_clusters(min_connections=3)
    print(f"  Found {len(clusters)} tight-knit groups:")
    for idx, cluster in enumerate(clusters, 1):
        print(f"  Group {idx}: {len(cluster)} members - {sorted(list(cluster)[:10])}")

    # Critical connections
    print_section("5. CRITICAL FRIENDSHIPS (Bridges)")
    print("  (Friendships that hold different groups together)")
    bridges = analyzer.find_bridges()
    if bridges:
        print(f"  Found {len(bridges)} critical friendship(s):")
        for u, v in bridges[:5]:  # Show first 5
            print(f"    Member {u} ←→ Member {v}")
    else:
        print("  No critical bridges found (very cohesive club!)")

    # Path analysis
    print_section("6. SOCIAL DISTANCE")
    print("  (How many friends-of-friends to connect two people?)")

    # Test a few paths
    test_pairs = [(0, 33), (0, 15), (5, 25)]
    for start, end in test_pairs:
        path = analyzer.get_shortest_path(start, end)
        if path:
            print(f"  Member {start} to Member {end}: {len(path) - 1} steps via {' → '.join(map(str, path))}")

    # Visualizations
    print_section("7. VISUALIZATIONS")
    print("Opening network visualizations...")
    print("[Close each window to see the next one]\n")

    input("Press Enter to see: Full Network...")
    visualizer.draw_basic_network(analyzer)

    input("Press Enter to see: Community Structure...")
    visualizer.draw_network_with_components(analyzer)

    if bridges:
        input("Press Enter to see: Critical Bridges...")
        visualizer.draw_network_with_bridges(analyzer)

    input("Press Enter to see: Member Importance...")
    visualizer.draw_network_with_node_importance(analyzer)

    # Summary
    print_section("ANALYSIS COMPLETE")
    print("\n📊 Key Findings:")
    print(f"  • This karate club has {stats['num_nodes']} members")
    print(f"  • Average member has {stats['avg_degree']:.1f} friends")
    print(f"  • Most connected: Member {top_members[0][0]} with {top_members[0][1]} friends")
    print(f"  • Found {len(clusters)} distinct social groups")
    if bridges:
        print(f"  • {len(bridges)} critical friendships bridge different groups")
    print("\n✓ Real-world social network successfully analyzed!")
    print("=" * 70)


if __name__ == "__main__":
    analyze_karate_club()