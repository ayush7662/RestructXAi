"""Graph Manager - Service for generating and managing graph structures."""

from graph_manager.graph_generator import (
    GraphGenerator,
    Node,
    Edge
)

__all__ = [
    "GraphGenerator",
    "Node",
    "Edge",
    "main"
]


def main() -> None:
    """Main entry point for graph-manager service."""
    print("Graph Manager Service")
    generator = GraphGenerator()
    
    # Example: Generate a sample graph
    graph = generator.generate_graph(num_nodes=5, num_edges=7)
    print(f"Generated graph with {graph['metadata']['total_nodes']} nodes and {graph['metadata']['total_edges']} edges")
