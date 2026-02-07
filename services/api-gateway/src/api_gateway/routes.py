"""API Gateway routes for handling frontend requests."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any, Optional, List
from pydantic import BaseModel

from graph_manager import GraphGenerator

router = APIRouter()

# Global graph generator instance
graph_generator = GraphGenerator()


class GenerateGraphRequest(BaseModel):
    """Request model for generating a graph."""
    num_nodes: int = 10
    num_edges: int = 15
    node_types: Optional[List[str]] = None
    edge_types: Optional[List[str]] = None


class CreateNodeRequest(BaseModel):
    """Request model for creating a node."""
    label: str
    node_type: str = "default"
    properties: Optional[Dict[str, Any]] = None


class CreateEdgeRequest(BaseModel):
    """Request model for creating an edge."""
    source_id: str
    target_id: str
    label: str = ""
    edge_type: str = "default"
    properties: Optional[Dict[str, Any]] = None


@router.get("/")
async def root() -> Dict[str, str]:
    """Root endpoint."""
    return {"message": "API Gateway is running", "service": "api-gateway"}


@router.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy", "service": "api-gateway"}


@router.post("/graph/generate")
async def generate_graph(request: GenerateGraphRequest) -> Dict[str, Any]:
    """Generate a new graph with specified parameters."""
    try:
        graph = graph_generator.generate_graph(
            num_nodes=request.num_nodes,
            num_edges=request.num_edges,
            node_types=request.node_types,
            edge_types=request.edge_types
        )
        return {
            "success": True,
            "data": graph,
            "message": "Graph generated successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating graph: {str(e)}")


@router.get("/graph")
async def get_graph() -> Dict[str, Any]:
    """Get the current graph."""
    try:
        graph = graph_generator.to_dict()
        return {
            "success": True,
            "data": graph,
            "message": "Graph retrieved successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving graph: {str(e)}")


@router.get("/graph/nodes")
async def get_nodes() -> Dict[str, Any]:
    """Get all nodes in the graph."""
    try:
        nodes = graph_generator.get_all_nodes()
        return {
            "success": True,
            "data": {
                "nodes": [node.to_dict() for node in nodes],
                "count": len(nodes)
            },
            "message": "Nodes retrieved successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving nodes: {str(e)}")


@router.get("/graph/edges")
async def get_edges() -> Dict[str, Any]:
    """Get all edges in the graph."""
    try:
        edges = graph_generator.get_all_edges()
        return {
            "success": True,
            "data": {
                "edges": [edge.to_dict() for edge in edges],
                "count": len(edges)
            },
            "message": "Edges retrieved successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving edges: {str(e)}")


@router.get("/graph/nodes/{node_id}")
async def get_node(node_id: str) -> Dict[str, Any]:
    """Get a specific node by ID."""
    try:
        node = graph_generator.get_node(node_id)
        if not node:
            raise HTTPException(status_code=404, detail=f"Node {node_id} not found")
        return {
            "success": True,
            "data": node.to_dict(),
            "message": "Node retrieved successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving node: {str(e)}")


@router.get("/graph/edges/{edge_id}")
async def get_edge(edge_id: str) -> Dict[str, Any]:
    """Get a specific edge by ID."""
    try:
        edge = graph_generator.get_edge(edge_id)
        if not edge:
            raise HTTPException(status_code=404, detail=f"Edge {edge_id} not found")
        return {
            "success": True,
            "data": edge.to_dict(),
            "message": "Edge retrieved successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving edge: {str(e)}")


@router.post("/graph/nodes")
async def create_node(request: CreateNodeRequest) -> Dict[str, Any]:
    """Create a new node."""
    try:
        node = graph_generator.create_node(
            label=request.label,
            node_type=request.node_type,
            properties=request.properties
        )
        return {
            "success": True,
            "data": node.to_dict(),
            "message": "Node created successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating node: {str(e)}")


@router.post("/graph/edges")
async def create_edge(request: CreateEdgeRequest) -> Dict[str, Any]:
    """Create a new edge."""
    try:
        edge = graph_generator.create_edge(
            source_id=request.source_id,
            target_id=request.target_id,
            label=request.label,
            edge_type=request.edge_type,
            properties=request.properties
        )
        if not edge:
            raise HTTPException(
                status_code=400,
                detail="Source or target node not found"
            )
        return {
            "success": True,
            "data": edge.to_dict(),
            "message": "Edge created successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating edge: {str(e)}")


@router.delete("/graph/nodes/{node_id}")
async def delete_node(node_id: str) -> Dict[str, Any]:
    """Delete a node and its associated edges."""
    try:
        success = graph_generator.delete_node(node_id)
        if not success:
            raise HTTPException(status_code=404, detail=f"Node {node_id} not found")
        return {
            "success": True,
            "message": f"Node {node_id} deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting node: {str(e)}")


@router.delete("/graph/edges/{edge_id}")
async def delete_edge(edge_id: str) -> Dict[str, Any]:
    """Delete an edge."""
    try:
        success = graph_generator.delete_edge(edge_id)
        if not success:
            raise HTTPException(status_code=404, detail=f"Edge {edge_id} not found")
        return {
            "success": True,
            "message": f"Edge {edge_id} deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting edge: {str(e)}")

