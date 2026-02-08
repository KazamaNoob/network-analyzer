import matplotlib.pyplot as plt
import networkx as nx
from network_analyzer import NetworkAnalyzer

def draw_basic_network(analyzer):
    G = nx.Graph()

    for node in analyzer.nodes:
        G.add_node(node)
    for u,v, wieght in analyzer.edges:
        G.add_edge(u, v)
    pos = nx.spring_layout(G)
    plt.figure(figsize=(10,8))
    nx.draw_networkx_nodes(G, pos, node_size=500, node_color='lightblue', alpha=0.9)

    nx.draw_networkx_edges(G,pos,width=2, alpha = 0.5)
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')

    plt.title("Network Graph", fontsize = 16)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def draw_network_with_components(analyzer):
    G = nx.Graph()
    for node in analyzer.nodes:
        G.add_node(node)
    for u,v,weight in analyzer.edges:
        G.add_edge(u, v)
    pos = nx.spring_layout(G, seed = 42)
    components = analyzer.find_connected_components()
    colors = ["lightblue", "lightgreen", "lightcoral", "lightyellow", "lightpink"]
    node_colors = []
    for node in G.nodes():
        for idx, (root, members) in enumerate(components.items()):
            if node in members:
                node_colors.append(colors[idx%len(colors)])
                break
    plt.figure(figsize=(10,8))
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color=node_colors, alpha=0.9)
    nx.draw_networkx_edges(G, pos, width=2, alpha = 0.5)
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    plt.title("Network with connected components (Different Colors)", fontsize = 16)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def draw_network_with_bridges(analyzer):
    G = nx.Graph()
    for node in analyzer.nodes:
        G.add_node(node)
    for u,v,weight in analyzer.edges:
        G.add_edge(u,v)
    pos = nx.spring_layout(G, seed = 42)
    bridges = analyzer.find_bridges()
    bridge_edges = [(u,v) for u,v in bridges]
    normal_edges = []
    for u,v,weight in analyzer.edges:
        if (u,v) not in bridge_edges and (v,u) not in bridge_edges:
            normal_edges.append((u,v))
    plt.figure(figsize=(10,8))
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='lightblue', alpha=0.9)
    if normal_edges:
        nx.draw_networkx_edges(G, pos, edgelist=normal_edges, width=2, alpha = 0.5, edge_color="gray")
    if bridge_edges:
        nx.draw_networkx_edges(G, pos, edgelist=bridge_edges, width=4, alpha = 0.8, edge_color="red")
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    plt.title(f"Network with bridges highlighted (red) - {len(bridges)} bridges found", fontsize = 16)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def draw_network_with_path(analyzer, start, end):
    G = nx.Graph()
    for node in analyzer.nodes:
        G.add_node(node)
    for u,v,weight in analyzer.edges:
        G.add_edge(u, v)
    pos = nx.spring_layout(G, seed = 42)
    path = analyzer.get_shortest_path(start, end)
    if not path:
        print(f"No path exists from {start} to {end}")
        return
    path_edges = []
    for i in range(len(path)-1):
        path_edges.append((path[i], path[i+1]))
    normal_edges = []
    for u,v,weight in analyzer.edges:
        if (u,v) not in path_edges and (v,u) not in path_edges:
            normal_edges.append((u,v))

    node_colors = []
    for node in G.nodes():
        if node in path:
            node_colors.append("yellow")
        else:
            node_colors.append("lightblue")
    plt.figure(figsize=(10,8))
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color=node_colors, alpha=0.9, linewidths=2, edgecolors="black")
    if normal_edges:
        nx.draw_networkx_edges(G, pos, edgelist=normal_edges, width=2, alpha = 0.3, edge_color="gray")
    if path_edges:
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=5, alpha = 0.8, edge_color="green")
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    plt.title(f"Shortest Path from {start} to {end}: {"->".join(map(str, path))}", fontsize = 16)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def draw_network_with_node_importance(analyzer):
    G = nx.Graph()
    for node in analyzer.nodes:
        G.add_node(node)
    for u,v,weight in analyzer.edges:
        G.add_edge(u, v)
    pos = nx.spring_layout(G, seed = 42)
    nodes_sizes = []
    for node in G.nodes():
        degree = analyzer.get_node_degree(node)
        nodes_sizes.append(300+degree*200)

    node_colors = []
    for node in G.nodes():
        coeff = analyzer.calculate_clustering_coefficient(node)
        node_colors.append(coeff)
    plt.figure(figsize=(12,10))
    nodes = nx.draw_networkx_nodes(G, pos, node_size=nodes_sizes, node_color=node_colors, cmap="RdYlGn", vmin=0,vmax=1, alpha=0.9, edgecolors="black", linewidths=2)
    nx.draw_networkx_edges(G, pos, width=2, alpha = 0.3)
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')

    cbar = plt.colorbar(nodes, label="Clustering Coefficient")
    cbar.set_ticks([0,0.5,1])
    cbar.set_ticklabels(["Low (0.0)", "Medium (0.5)", "High (1.0)"])
    plt.title(f"Node Importance Size = Degree, color = Clustering Coefficient", fontsize = 16)
    plt.axis('off')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    analyzer = NetworkAnalyzer()
    analyzer.add_edge(0, 1)
    analyzer.add_edge(1, 2)
    analyzer.add_edge(2, 0)
    analyzer.add_edge(0, 5)
    analyzer.add_edge(5, 6)
    analyzer.add_edge(3, 4)

    print("Drawing network with node importance...")
    draw_network_with_node_importance(analyzer)