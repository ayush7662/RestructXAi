# Graph Manager

Graph Manager service for RestructXAI - A Python service for generating and managing graph structures with nodes and edges.

## 📋 Table of Contents

- [Overview](#overview)
- [File Structure](#file-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Reference](#api-reference)
- [Examples](#examples)

## 🎯 Overview

The Graph Manager provides core functionality for creating, managing, and manipulating graph structures. It serves as the backend engine for the API Gateway service.

### Features

- **Node Management**: Create, retrieve, and delete nodes
- **Edge Management**: Create, retrieve, and delete edges
- **Graph Generation**: Generate random graphs with customizable parameters
- **Data Structures**: Type-safe node and edge data classes
- **Metadata Tracking**: Automatic timestamp and metadata generation

## 📁 File Structure

```
services/graph-manager/
├── src/
│   └── graph_manager/
│       ├── __init__.py          # Package initialization and exports
│       └── graph_generator.py   # Core graph generation and management logic
├── pyproject.toml                # Project dependencies and metadata
└── README.md                     # This file
```

### Key Files

- **`graph_generator.py`**: Contains `Node`, `Edge`, and `GraphGenerator` classes
- **`__init__.py`**: Exports public API and provides main entry point

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher

### Setup Steps

1. **Navigate to the project root:**
   ```bash
   cd E:\RestructXAI
   ```

2. **Activate virtual environment:**
   ```bash
   .venv\Scripts\Activate.ps1  # Windows PowerShell
   # or
   source .venv/bin/activate    # Linux/Mac
   ```

3. **Install the package:**
   ```bash
   pip install -e services/graph-manager
   ```

## 💻 Usage

### Basic Usage

```python
from graph_manager import GraphGenerator

# Create a graph generator instance
generator = GraphGenerator()

# Generate a graph with default parameters
graph = generator.generate_graph(num_nodes=10, num_edges=15)

# Access nodes and edges
nodes = generator.get_all_nodes()
edges = generator.get_all_edges()

# Convert to dictionary for JSON serialization
graph_dict = generator.to_dict()
```

### Creating Nodes

```python
from graph_manager import GraphGenerator

generator = GraphGenerator()

# Create a node with default type
node = generator.create_node(
    label="My Node",
    node_type="default",
    properties={"key": "value", "priority": 5}
)

print(f"Created node: {node.id}")
```

### Creating Edges

```python
from graph_manager import GraphGenerator

generator = GraphGenerator()

# Create two nodes first
node1 = generator.create_node(label="Node 1")
node2 = generator.create_node(label="Node 2")

# Create an edge between them
edge = generator.create_edge(
    source_id=node1.id,
    target_id=node2.id,
    label="Connection",
    edge_type="relation",
    properties={"weight": 10}
)

print(f"Created edge: {edge.id}")
```

### Generating Random Graphs

```python
from graph_manager import GraphGenerator

generator = GraphGenerator()

# Generate a graph with custom parameters
graph = generator.generate_graph(
    num_nodes=20,
    num_edges=30,
    node_types=["type_a", "type_b", "type_c"],
    edge_types=["relation", "connection", "link"]
)

print(f"Generated {graph['metadata']['total_nodes']} nodes")
print(f"Generated {graph['metadata']['total_edges']} edges")
```

### Running as a Service

```bash
# From the root directory
python -m graph_manager
```

This will run the example in the `main()` function.

## 📚 API Reference

### Classes

#### `Node`

Represents a node in the graph.

**Attributes:**
- `id` (str): Unique identifier (UUID)
- `label` (str): Human-readable label
- `type` (str): Node type classification
- `properties` (Dict[str, Any]): Custom properties dictionary
- `created_at` (str): ISO format timestamp

**Methods:**
- `to_dict() -> Dict[str, Any]`: Convert node to dictionary

#### `Edge`

Represents an edge (connection) between two nodes.

**Attributes:**
- `id` (str): Unique identifier (UUID)
- `source` (str): Source node ID
- `target` (str): Target node ID
- `label` (str): Human-readable label
- `type` (str): Edge type classification
- `properties` (Dict[str, Any]): Custom properties dictionary
- `created_at` (str): ISO format timestamp

**Methods:**
- `to_dict() -> Dict[str, Any]`: Convert edge to dictionary

#### `GraphGenerator`

Main class for graph generation and management.

**Methods:**

##### `create_node(label: str, node_type: str = "default", properties: Optional[Dict[str, Any]] = None) -> Node`

Create a new node in the graph.

**Parameters:**
- `label` (str): Node label
- `node_type` (str, optional): Node type (default: "default")
- `properties` (Dict, optional): Custom properties

**Returns:** `Node` object

##### `create_edge(source_id: str, target_id: str, label: str = "", edge_type: str = "default", properties: Optional[Dict[str, Any]] = None) -> Optional[Edge]`

Create a new edge between two nodes.

**Parameters:**
- `source_id` (str): Source node ID
- `target_id` (str): Target node ID
- `label` (str, optional): Edge label
- `edge_type` (str, optional): Edge type (default: "default")
- `properties` (Dict, optional): Custom properties

**Returns:** `Edge` object or `None` if nodes don't exist

##### `generate_graph(num_nodes: int = 10, num_edges: int = 15, node_types: Optional[List[str]] = None, edge_types: Optional[List[str]] = None) -> Dict[str, Any]`

Generate a random graph with specified parameters.

**Parameters:**
- `num_nodes` (int, optional): Number of nodes (default: 10)
- `num_edges` (int, optional): Number of edges (default: 15)
- `node_types` (List[str], optional): List of node type names
- `edge_types` (List[str], optional): List of edge type names

**Returns:** Dictionary with nodes, edges, and metadata

##### `get_node(node_id: str) -> Optional[Node]`

Get a node by ID.

**Returns:** `Node` object or `None` if not found

##### `get_edge(edge_id: str) -> Optional[Edge]`

Get an edge by ID.

**Returns:** `Edge` object or `None` if not found

##### `get_all_nodes() -> List[Node]`

Get all nodes in the graph.

**Returns:** List of `Node` objects

##### `get_all_edges() -> List[Edge]`

Get all edges in the graph.

**Returns:** List of `Edge` objects

##### `to_dict() -> Dict[str, Any]`

Convert the entire graph to a dictionary.

**Returns:** Dictionary with structure:
```python
{
    "nodes": [...],
    "edges": [...],
    "metadata": {
        "total_nodes": int,
        "total_edges": int,
        "generated_at": str
    }
}
```

##### `delete_node(node_id: str) -> bool`

Delete a node and all its associated edges.

**Returns:** `True` if deleted, `False` if not found

##### `delete_edge(edge_id: str) -> bool`

Delete an edge.

**Returns:** `True` if deleted, `False` if not found

## 📖 Examples

### Example 1: Building a Custom Graph

```python
from graph_manager import GraphGenerator

generator = GraphGenerator()

# Create nodes
users = []
for i in range(5):
    user = generator.create_node(
        label=f"User {i+1}",
        node_type="user",
        properties={"user_id": i, "active": True}
    )
    users.append(user)

# Create edges (connections between users)
for i in range(len(users) - 1):
    generator.create_edge(
        source_id=users[i].id,
        target_id=users[i+1].id,
        label="follows",
        edge_type="social",
        properties={"since": "2024-01-01"}
    )

# Get the graph
graph = generator.to_dict()
print(f"Graph has {graph['metadata']['total_nodes']} nodes")
print(f"Graph has {graph['metadata']['total_edges']} edges")
```

### Example 2: Querying Graph Data

```python
from graph_manager import GraphGenerator

generator = GraphGenerator()
generator.generate_graph(num_nodes=10, num_edges=15)

# Get all nodes
all_nodes = generator.get_all_nodes()
print(f"Total nodes: {len(all_nodes)}")

# Get a specific node
if all_nodes:
    first_node = generator.get_node(all_nodes[0].id)
    print(f"First node: {first_node.label}")

# Get all edges
all_edges = generator.get_all_edges()
print(f"Total edges: {len(all_edges)}")

# Find edges connected to a specific node
if all_nodes and all_edges:
    node_id = all_nodes[0].id
    connected_edges = [
        edge for edge in all_edges
        if edge.source == node_id or edge.target == node_id
    ]
    print(f"Node {node_id} has {len(connected_edges)} connections")
```

### Example 3: Graph Manipulation

```python
from graph_manager import GraphGenerator

generator = GraphGenerator()
generator.generate_graph(num_nodes=5, num_edges=7)

# Get initial state
initial_nodes = len(generator.get_all_nodes())
print(f"Initial nodes: {initial_nodes}")

# Add a new node
new_node = generator.create_node(
    label="New Node",
    node_type="custom",
    properties={"added": True}
)

# Connect it to existing nodes
existing_nodes = generator.get_all_nodes()[:2]
for node in existing_nodes:
    generator.create_edge(
        source_id=new_node.id,
        target_id=node.id,
        label="connects_to"
    )

# Delete a node (and its edges)
if existing_nodes:
    generator.delete_node(existing_nodes[0].id)

# Final state
final_nodes = len(generator.get_all_nodes())
final_edges = len(generator.get_all_edges())
print(f"Final nodes: {final_nodes}")
print(f"Final edges: {final_edges}")
```

### Example 4: Exporting Graph Data

```python
from graph_manager import GraphGenerator
import json

generator = GraphGenerator()
generator.generate_graph(num_nodes=10, num_edges=15)

# Convert to dictionary
graph_dict = generator.to_dict()

# Export to JSON
json_output = json.dumps(graph_dict, indent=2)
print(json_output)

# Save to file
with open("graph_export.json", "w") as f:
    json.dump(graph_dict, f, indent=2)
```

## 🔗 Integration with API Gateway

The Graph Manager is designed to be used by the API Gateway service. The API Gateway imports and uses `GraphGenerator` to handle all graph operations requested by frontend clients.

**Integration Flow:**
```
Frontend → API Gateway → GraphGenerator → JSON Response → Frontend
```

## 🛠️ Development

### Dependencies

This service has no external dependencies - it uses only Python standard library:
- `uuid`: For generating unique IDs
- `datetime`: For timestamp generation
- `dataclasses`: For data structure definitions
- `typing`: For type hints

### Testing

You can test the service by running:

```bash
python -m graph_manager
```

This will execute the example in the `main()` function.

### Extending the Service

To add new features:

1. Add new methods to `GraphGenerator` class
2. Update `__init__.py` to export new classes/functions if needed
3. Update API Gateway routes to expose new functionality

## 📝 License

Part of the RestructXAI project.

## 🤝 Contributing

This is an internal service for the RestructXAI project. For contributions, please follow the project's contribution guidelines.

---

**Service Status**: ✅ Active  
**Version**: 0.1.0  
**Last Updated**: 2024

