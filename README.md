# Network Analyzer

A Python-based network analysis tool built from scratch using fundamental Data Structures and Algorithms.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Overview

This project implements graph analysis algorithms without relying on high-level libraries for the core logic. It demonstrates practical applications of:

- **Union-Find** with path compression for connected components
- **Heaps** for efficient top-k node ranking
- **BFS** for shortest path finding
- **Graph algorithms** for clustering and bridge detection

## ✨ Features

### Core Analysis
- **Connected Components Detection** - Find separate groups using Union-Find
- **Node Ranking** - Identify most connected nodes using heaps
- **Clustering Coefficient** - Measure network density
- **Community Detection** - Find tight-knit groups
- **Bridge Detection** - Identify critical connections
- **Shortest Path** - BFS-based pathfinding

### Visualization
- Network graphs with customizable layouts
- Component highlighting with distinct colors
- Bridge edge highlighting
- Path visualization
- Node importance by size and color

### Data Loading
- CSV edge lists
- JSON format
- Sample dataset generation

## 🚀 Quick Start

### Installation
```bash
# Clone the repository
git clone https://github.com/KazamaNoob/network-analyzer.git
cd network-analyzer

# Install dependencies
pip install matplotlib networkx
```

### Basic Usage
```python
from network_analyzer import NetworkAnalyzer

# Create a network
analyzer = NetworkAnalyzer()
analyzer.add_edge(0, 1)
analyzer.add_edge(1, 2)
analyzer.add_edge(2, 0)

# Analyze
stats = analyzer.get_network_stats()
components = analyzer.find_connected_components()
top_nodes = analyzer.find_top_k_nodes(5)

print(f"Network has {stats['num_nodes']} nodes")
print(f"Top nodes: {top_nodes}")
```

### Run Demo
```bash
python demo.py
```

### Analyze Real Data
```bash
python real_data_analysis.py
```

## 📊 Example Output
```
======================================================================
  NETWORK STATISTICS
======================================================================
  Nodes:              34
  Edges:              78
  Components:         1
  Average Degree:     4.59

======================================================================
  TOP NODES BY CONNECTIONS
======================================================================
  #1 - Node 33: 17 connections
  #2 - Node 0: 16 connections
  #3 - Node 32: 12 connections
```

## 🏗️ Project Structure
```
network-analyzer/
├── network_analyzer.py    # Core analysis engine
├── data_loader.py         # Data loading utilities
├── visualizer.py          # Visualization functions
├── demo.py               # Complete demo
├── real_data_analysis.py # Real dataset analysis
└── README.md             # This file
```

## 🧠 Algorithms Implemented

### Union-Find (Disjoint Set Union)
- Path compression optimization
- Union by rank
- O(α(n)) amortized time complexity

### BFS (Breadth-First Search)
- Shortest path finding
- Component traversal
- O(V + E) time complexity

### Heap Operations
- Top-k node selection
- Priority queue for clustering
- O(log n) insert/extract

### Graph Algorithms
- Clustering coefficient calculation
- Bridge detection
- Community detection using BFS

## 📈 Performance

- **Union-Find**: Near-constant time operations with path compression
- **BFS**: Linear in vertices + edges
- **Top-K**: O(n log k) using min-heap
- **Clustering**: O(V × E) for dense graphs

## 🎨 Visualizations

The tool generates interactive visualizations including:

1. **Basic Network Graph** - Standard node-edge layout
2. **Component Coloring** - Different colors for each component
3. **Bridge Highlighting** - Critical edges in red
4. **Path Visualization** - Shortest paths highlighted
5. **Node Importance** - Size by degree, color by clustering

## 📚 Datasets Tested

- **Zachary's Karate Club** (34 nodes, 78 edges)
- Custom synthetic networks
- CSV/JSON imports

## 🛠️ Built With

- **Python 3.8+** - Core implementation
- **matplotlib** - Visualization
- **NetworkX** - Layout algorithms only (not for analysis)

## 💡 Learning Outcomes

This project demonstrates:
- Implementation of classic graph algorithms from scratch
- Efficient data structure usage
- Real-world application of DSA concepts
- Professional code organization
- Data visualization techniques

## 🔮 Future Enhancements

- [ ] Weighted graph support for all algorithms
- [ ] Directed graph analysis
- [ ] More community detection algorithms (Louvain, Label Propagation)
- [ ] Betweenness/closeness centrality
- [ ] Graph generation algorithms
- [ ] Interactive web interface
- [ ] Parallel processing for large graphs

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Zachary's Karate Club dataset for testing
- Classic graph algorithm research papers
- Python data structures and algorithms community

## 👤 Author

**Parikshit**
- GitHub: [KazamaNoob](https://github.com/KazamaNoob)
- LinkedIn: [Parikshit](https://www.linkedin.com/in/parikshit-0a455a377/)

---

⭐ If you found this project helpful, please consider giving it a star!