"""
Network Analyzer - Core Analysis Engine

Implements graph analysis algorithms using fundamental data structures:
- Union-Find for connected components
- Heaps for top-k node ranking
- BFS for shortest paths
- Graph algorithms for clustering and bridge detection

Author: Parikshit
"""

import heapq
from collections import defaultdict, deque


# ============================================================================
# UNION-FIND (Disjoint Set Union)
# ============================================================================

class UnionFind:
    """
    Union-Find (Disjoint Set Union) data structure with optimizations.

    Supports efficient operations for tracking connected components:
    - find(): Get component representative (with path compression)
    - union(): Merge two components (with union by rank)
    - get_components(): Return all connected components

    Time Complexity: O(α(n)) amortized per operation (near constant)
    where α is the inverse Ackermann function
    """

    def __init__(self, n):
        """
        Initialize Union-Find structure for n elements.

        Args:
            n: Number of elements (0 to n-1)
        """
        self.n = n
        self.parent = list(range(n))  # Each element is its own parent initially
        self.rank = [0] * n  # Rank for union by rank optimization
        self.component_size = [1] * n  # Track size of each component

    def find(self, x):
        """
        Find the root/representative of element x with path compression.

        Path compression: Make all nodes on the path point directly to root
        for faster future queries.

        Args:
            x: Element to find root for

        Returns:
            Root element of x's component
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x, y):
        """
        Merge the components containing x and y using union by rank.

        Union by rank: Attach smaller tree under larger tree to keep
        tree height minimal.

        Args:
            x: First element
            y: Second element

        Returns:
            True if components were merged, False if already in same component
        """
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False  # Already in same component

        # Union by rank: attach smaller tree under larger tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
            self.component_size[root_y] += self.component_size[root_x]
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
            self.component_size[root_x] += self.component_size[root_y]
        else:
            self.parent[root_y] = root_x
            self.component_size[root_x] += self.component_size[root_y]
            self.rank[root_x] += 1

        return True

    def get_components(self):
        """
        Get all connected components.

        Returns:
            Dictionary mapping root -> list of elements in that component
            Example: {0: [0, 1, 2], 3: [3, 4]}
        """
        components = defaultdict(list)
        for i in range(self.n):
            root = self.find(i)
            components[root].append(i)
        return dict(components)


# ============================================================================
# NETWORK ANALYZER - Main Analysis Engine
# ============================================================================

class NetworkAnalyzer:
    """
    Main network analysis class for graph operations.

    Supports:
    - Adding edges to build networks
    - Finding connected components (Union-Find)
    - Calculating node degrees and clustering coefficients
    - Detecting dense clusters
    - Finding critical bridges
    - Computing shortest paths (BFS)
    - Network statistics
    """

    def __init__(self):
        """Initialize an empty network."""
        self.nodes = set()  # All nodes in the network
        self.edges = []  # List of (u, v, weight) tuples
        self.adjacency_list = defaultdict(list)  # node -> [(neighbor, weight), ...]

    def add_edge(self, u, v, weight=1.0):
        """
        Add an undirected edge to the network.

        Args:
            u: First node
            v: Second node
            weight: Edge weight (default 1.0)
        """
        self.nodes.add(u)
        self.nodes.add(v)
        self.edges.append((u, v, weight))

        # Add to adjacency list (undirected, so add both directions)
        self.adjacency_list[u].append((v, weight))
        self.adjacency_list[v].append((u, weight))

    def get_node_degree(self, node):
        """
        Get the degree (number of connections) of a node.

        Args:
            node: Node to query

        Returns:
            Number of edges connected to this node
        """
        return len(self.adjacency_list[node])

    def find_connected_components(self):
        """
        Find all connected components using Union-Find.

        Returns:
            Dictionary mapping root -> list of nodes in that component

        Time Complexity: O(E * α(V)) where E = edges, V = vertices
        """
        if not self.nodes:
            return {}

        n = max(self.nodes) + 1
        uf = UnionFind(n)

        # Union all edges
        for u, v, _ in self.edges:
            uf.union(u, v)

        return uf.get_components()

    def find_top_k_nodes(self, k):
        """
        Find the k most connected nodes using a heap.

        Args:
            k: Number of top nodes to return

        Returns:
            List of (node, degree) tuples, sorted by degree descending

        Time Complexity: O(V log V) where V = number of vertices
        """
        heap = []

        # Build max heap (negate degrees for min heap to work as max heap)
        for node in self.nodes:
            degree = self.get_node_degree(node)
            heapq.heappush(heap, (-degree, node))

        # Extract top k
        top_k = []
        for _ in range(min(k, len(self.nodes))):
            if heap:
                neg_degree, node = heapq.heappop(heap)
                top_k.append((node, -neg_degree))

        return top_k

    def calculate_clustering_coefficient(self, node):
        """
        Calculate the clustering coefficient for a node.

        Measures how connected a node's neighbors are to each other.
        Coefficient = (actual connections between neighbors) / (possible connections)

        Args:
            node: Node to analyze

        Returns:
            Clustering coefficient between 0.0 and 1.0
            - 1.0: All neighbors are connected (forms complete subgraph)
            - 0.0: No neighbors are connected

        Time Complexity: O(k^2) where k = node degree
        """
        neighbors = self.adjacency_list[node]

        if len(neighbors) < 2:
            return 0.0  # Need at least 2 neighbors to form triangles

        # Count connections between neighbors
        connections = 0
        for i in range(len(neighbors)):
            for j in range(i + 1, len(neighbors)):
                neighbor_i = neighbors[i][0]
                neighbor_j = neighbors[j][0]

                # Check if neighbor_i and neighbor_j are connected
                if any(n == neighbor_j for n, w in self.adjacency_list[neighbor_i]):
                    connections += 1

        # Calculate coefficient
        possible_connections = (len(neighbors) * (len(neighbors) - 1)) / 2
        return connections / possible_connections if possible_connections > 0 else 0.0

    def detect_local_clusters(self, min_connections):
        """
        Detect dense local clusters using BFS.

        Finds groups of highly connected nodes where each node has at least
        min_connections neighbors.

        Args:
            min_connections: Minimum degree required for cluster membership

        Returns:
            List of sets, each set is a cluster of node IDs

        Time Complexity: O(V + E) where V = vertices, E = edges
        """
        clusters = []
        visited = set()

        for node in self.nodes:
            # Skip if already clustered or degree too low
            if node in visited or self.get_node_degree(node) < min_connections:
                continue

            # BFS to find this node's cluster
            cluster = set()
            queue = deque([node])

            while queue:
                curr = queue.popleft()

                if curr in visited:
                    continue

                visited.add(curr)
                cluster.add(curr)

                # Add highly connected neighbors
                for neighbor, _ in self.adjacency_list[curr]:
                    if neighbor not in visited and self.get_node_degree(neighbor) >= min_connections:
                        queue.append(neighbor)

            # Only keep clusters with enough nodes
            if len(cluster) >= min_connections:
                clusters.append(cluster)

        return clusters

    def _count_components_from_adjacency(self):
        """
        Helper: Count connected components using current adjacency list.

        Used by find_bridges() to check connectivity after edge removal.

        Returns:
            Number of connected components

        Time Complexity: O(V + E)
        """
        visited = set()
        count = 0

        for node in self.nodes:
            if node not in visited:
                count += 1

                # BFS to mark all nodes in this component
                queue = deque([node])
                while queue:
                    curr = queue.popleft()
                    if curr in visited:
                        continue

                    visited.add(curr)
                    for neighbor, _ in self.adjacency_list[curr]:
                        if neighbor not in visited:
                            queue.append(neighbor)

        return count

    def find_bridges(self):
        """
        Find all bridge edges (critical connections).

        A bridge is an edge whose removal increases the number of
        connected components (disconnects the graph).

        Returns:
            List of (u, v) tuples representing bridge edges

        Time Complexity: O(E * (V + E)) - can be optimized with Tarjan's algorithm
        Note: This is a simple but slower approach for educational purposes
        """
        bridges = []
        original_components = self._count_components_from_adjacency()

        for edge in self.edges:
            u, v, weight = edge

            # Temporarily remove edge
            self.adjacency_list[u].remove((v, weight))
            self.adjacency_list[v].remove((u, weight))

            # Check if removal increased components
            new_components = self._count_components_from_adjacency()

            if new_components > original_components:
                bridges.append((u, v))

            # Restore edge
            self.adjacency_list[u].append((v, weight))
            self.adjacency_list[v].append((u, weight))

        return bridges

    def get_shortest_path(self, start, end):
        """
        Find shortest path between two nodes using BFS.

        Args:
            start: Starting node
            end: Target node

        Returns:
            List of nodes representing the path from start to end
            Empty list if no path exists

        Time Complexity: O(V + E) where V = vertices, E = edges
        """
        if start == end:
            return [start]

        visited = set()
        queue = deque([start])
        parent = {}  # Track path: node -> parent node

        while queue:
            node = queue.popleft()

            if node in visited:
                continue

            visited.add(node)

            # Found the target
            if node == end:
                # Reconstruct path by following parent pointers
                path = []
                curr = end
                while curr is not None:
                    path.append(curr)
                    curr = parent.get(curr)
                path.reverse()
                return path

            # Explore neighbors
            for neighbor, _ in self.adjacency_list[node]:
                if neighbor not in visited:
                    parent[neighbor] = node
                    queue.append(neighbor)

        return []  # No path found

    def get_network_stats(self):
        """
        Calculate overall network statistics.

        Returns:
            Dictionary with:
            - num_nodes: Total number of nodes
            - num_edges: Total number of edges
            - num_components: Number of connected components
            - largest_component_size: Size of largest component
            - avg_degree: Average node degree
        """
        if not self.nodes:
            return {
                'num_nodes': 0,
                'num_edges': 0,
                'num_components': 0,
                'avg_degree': 0,
                'largest_component_size': 0
            }

        components = self.find_connected_components()

        return {
            'num_nodes': len(self.nodes),
            'num_edges': len(self.edges),
            'num_components': len(components),
            'largest_component_size': max(len(comp) for comp in components.values()),
            'avg_degree': sum(self.get_node_degree(n) for n in self.nodes) / len(self.nodes)
        }