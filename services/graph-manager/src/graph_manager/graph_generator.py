"""Graph generator module for creating and managing graphs."""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import uuid
from datetime import datetime


@dataclass
class Node:
    """Represents a node in the graph."""
    id: str
    label: str
    type: str
    properties: Dict[str, Any]
    created_at: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert node to dictionary."""
        return asdict(self)


@dataclass
class Edge:
    """Represents an edge in the graph."""
    id: str
    source: str
    target: str
    label: str
    type: str
    properties: Dict[str, Any]
    created_at: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert edge to dictionary."""
        return asdict(self)


class GraphGenerator:
    """Generates and manages graph structures."""

    def __init__(self):
        """Initialize the graph generator."""
        self.nodes: Dict[str, Node] = {}
        self.edges: Dict[str, Edge] = {}

    def create_node(
        self,
        label: str,
        node_type: str = "default",
        properties: Optional[Dict[str, Any]] = None
    ) -> Node:
        """Create a new node in the graph."""
        node_id = str(uuid.uuid4())
        node = Node(
            id=node_id,
            label=label,
            type=node_type,
            properties=properties or {},
            created_at=datetime.now().isoformat()
        )
        self.nodes[node_id] = node
        return node

    def create_edge(
        self,
        source_id: str,
        target_id: str,
        label: str = "",
        edge_type: str = "default",
        properties: Optional[Dict[str, Any]] = None
    ) -> Optional[Edge]:
        """Create a new edge between two nodes."""
        if source_id not in self.nodes or target_id not in self.nodes:
            return None

        edge_id = str(uuid.uuid4())
        edge = Edge(
            id=edge_id,
            source=source_id,
            target=target_id,
            label=label,
            type=edge_type,
            properties=properties or {},
            created_at=datetime.now().isoformat()
        )
        self.edges[edge_id] = edge
        return edge

    def get_node(self, node_id: str) -> Optional[Node]:
        """Get a node by ID."""
        return self.nodes.get(node_id)

    def get_edge(self, edge_id: str) -> Optional[Edge]:
        """Get an edge by ID."""
        return self.edges.get(edge_id)

    def get_all_nodes(self) -> List[Node]:
        """Get all nodes in the graph."""
        return list(self.nodes.values())

    def get_all_edges(self) -> List[Edge]:
        """Get all edges in the graph."""
        return list(self.edges.values())

    def generate_graph(
        self,
        num_nodes: int = 10,
        num_edges: int = 15,
        node_types: Optional[List[str]] = None,
        edge_types: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Generate a random graph with specified parameters."""
        # Clear existing graph
        self.nodes.clear()
        self.edges.clear()

        node_types = node_types or ["type_a", "type_b", "type_c"]
        edge_types = edge_types or ["relation", "connection", "link"]

        # Generate nodes
        for i in range(num_nodes):
            node_type = node_types[i % len(node_types)]
            self.create_node(
                label=f"Node {i+1}",
                node_type=node_type,
                properties={
                    "index": i,
                    "value": i * 10,
                    "category": node_type
                }
            )

        # Generate edges
        
        node_ids = list(self.nodes.keys())
        for i in range(min(num_edges, len(node_ids) * (len(node_ids) - 1) // 2)):
            source = node_ids[i % len(node_ids)]
            target = node_ids[(i + 1) % len(node_ids)]
            edge_type = edge_types[i % len(edge_types)]
            
            if source != target:
                self.create_edge(
                    source_id=source,
                    target_id=target,
                    label=f"Edge {i+1}",
                    edge_type=edge_type,
                    properties={
                        "weight": i + 1,
                        "direction": "forward"
                    }
                )

        return self.to_dict()

    def to_dict(self) -> Dict[str, Any]:
        """Convert the entire graph to a dictionary."""
        return {
            "nodes": [node.to_dict() for node in self.get_all_nodes()],
            "edges": [edge.to_dict() for edge in self.get_all_edges()],
            "metadata": {
                "total_nodes": len(self.nodes),
                "total_edges": len(self.edges),
                "generated_at": datetime.now().isoformat()
            }
        }

    def delete_node(self, node_id: str) -> bool:
        """Delete a node and all its associated edges."""
        if node_id not in self.nodes:
            return False

        # Remove all edges connected to this node
        edges_to_remove = [
            edge_id for edge_id, edge in self.edges.items()
            if edge.source == node_id or edge.target == node_id
        ]
        for edge_id in edges_to_remove:
            del self.edges[edge_id]

        # Remove the node
        del self.nodes[node_id]
        return True

    def delete_edge(self, edge_id: str) -> bool:
        """Delete an edge."""
        if edge_id not in self.edges:
            return False
        del self.edges[edge_id]
        return True

