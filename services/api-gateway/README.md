# API Gateway

API Gateway service for RestructXAI - A FastAPI-based service that provides a RESTful API interface for the Graph Manager, enabling frontend applications to interact with graph generation and management functionality.

## 📋 Table of Contents

- [Overview](#overview)
- [File Structure](#file-structure)
- [Installation](#installation)
- [Running the Service](#running-the-service)
- [API Endpoints](#api-endpoints)
- [Process Flow](#process-flow)
- [Frontend Integration](#frontend-integration)
- [Response Format](#response-format)
- [Development](#development)

## 🎯 Overview

The API Gateway serves as the communication layer between frontend applications and the Graph Manager service. It provides:

- **RESTful API endpoints** for graph operations
- **JSON responses** optimized for frontend consumption
- **CORS support** for cross-origin requests
- **Interactive API documentation** via Swagger UI
- **Error handling** with meaningful error messages

### Base URL

```
http://localhost:8000
```

### API Base Path

```
http://localhost:8000/api
```

## 📁 File Structure

```
services/api-gateway/
├── src/
│   └── api_gateway/
│       ├── __init__.py          # Package initialization and main entry point
│       ├── app.py                # FastAPI application setup and CORS configuration
│       └── routes.py             # API route definitions and request handlers
├── pyproject.toml                # Project dependencies and metadata
└── README.md                     # This file
```

### Key Files

- **`app.py`**: Configures the FastAPI application, CORS middleware, and includes the router
- **`routes.py`**: Defines all API endpoints, request models, and business logic
- **`__init__.py`**: Exports the main application and provides the `main()` function for running the service

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher
- Virtual environment (recommended)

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

3. **Install dependencies:**
   ```bash
   # Install graph-manager (dependency)
   pip install -e services/graph-manager
   
   # Install api-gateway
   pip install -e services/api-gateway
   
   # Install required packages
   pip install fastapi uvicorn pydantic
   ```

## 🏃 Running the Service

### Method 1: Using uvicorn (Recommended)

From the `services/api-gateway/src` directory:

```bash
cd services/api-gateway/src
uvicorn api_gateway.app:app --host 0.0.0.0 --port 8000 --reload
```

The `--reload` flag enables auto-reload during development.

### Method 2: Using Python Module

From the root directory with PYTHONPATH set:

```bash
cd E:\RestructXAI
$env:PYTHONPATH = "services\api-gateway\src;services\graph-manager\src"
python -m api_gateway
```

### Method 3: Using Entry Point Script

If installed with `pip install -e .`:

```bash
api-gateway
```

### Verify Service is Running

Once started, you should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

Test the health endpoint:
```bash
curl http://localhost:8000/api/health
```

## 📡 API Endpoints

All endpoints return JSON responses. The base URL for all API endpoints is `http://localhost:8000/api`.

### Interactive Documentation

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Health & Status

#### `GET /api/health`

Check if the API Gateway is running.

**URL:** `http://localhost:8000/api/health`

**Response:**
```json
{
  "status": "healthy",
  "service": "api-gateway"
}
```

#### `GET /api/`

Root endpoint with service information.

**URL:** `http://localhost:8000/api/`

**Response:**
```json
{
  "message": "API Gateway is running",
  "service": "api-gateway"
}
```

### Graph Operations

#### `POST /api/graph/generate`

Generate a new graph with specified parameters.

**URL:** `http://localhost:8000/api/graph/generate`

**Request Body:**
```json
{
  "num_nodes": 10,
  "num_edges": 15,
  "node_types": ["type_a", "type_b", "type_c"],
  "edge_types": ["relation", "connection"]
}
```

**Parameters:**
- `num_nodes` (int, optional): Number of nodes to generate (default: 10)
- `num_edges` (int, optional): Number of edges to generate (default: 15)
- `node_types` (array, optional): List of node type names
- `edge_types` (array, optional): List of edge type names

**Response:**
```json
{
  "success": true,
  "data": {
    "nodes": [...],
    "edges": [...],
    "metadata": {
      "total_nodes": 10,
      "total_edges": 15,
      "generated_at": "2024-01-01T12:00:00"
    }
  },
  "message": "Graph generated successfully"
}
```

**Example (PowerShell):**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/graph/generate" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"num_nodes": 10, "num_edges": 15}'
```

**Example (curl):**
```bash
curl -X POST http://localhost:8000/api/graph/generate \
  -H "Content-Type: application/json" \
  -d '{"num_nodes": 10, "num_edges": 15}'
```

#### `GET /api/graph`

Get the complete current graph.

**URL:** `http://localhost:8000/api/graph`

**Response:**
```json
{
  "success": true,
  "data": {
    "nodes": [
      {
        "id": "uuid-here",
        "label": "Node 1",
        "type": "type_a",
        "properties": {"index": 0, "value": 0},
        "created_at": "2024-01-01T12:00:00"
      }
    ],
    "edges": [
      {
        "id": "uuid-here",
        "source": "node-uuid-1",
        "target": "node-uuid-2",
        "label": "Edge 1",
        "type": "relation",
        "properties": {"weight": 1},
        "created_at": "2024-01-01T12:00:00"
      }
    ],
    "metadata": {
      "total_nodes": 10,
      "total_edges": 15,
      "generated_at": "2024-01-01T12:00:00"
    }
  },
  "message": "Graph retrieved successfully"
}
```

### Node Operations

#### `GET /api/graph/nodes`

Get all nodes in the graph.

**URL:** `http://localhost:8000/api/graph/nodes`

**Response:**
```json
{
  "success": true,
  "data": {
    "nodes": [...],
    "count": 10
  },
  "message": "Nodes retrieved successfully"
}
```

#### `GET /api/graph/nodes/{node_id}`

Get a specific node by ID.

**URL:** `http://localhost:8000/api/graph/nodes/{node_id}`

**Example:** `http://localhost:8000/api/graph/nodes/123e4567-e89b-12d3-a456-426614174000`

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "label": "Node 1",
    "type": "type_a",
    "properties": {"index": 0},
    "created_at": "2024-01-01T12:00:00"
  },
  "message": "Node retrieved successfully"
}
```

#### `POST /api/graph/nodes`

Create a new node.

**URL:** `http://localhost:8000/api/graph/nodes`

**Request Body:**
```json
{
  "label": "My New Node",
  "node_type": "custom_type",
  "properties": {
    "custom_field": "value",
    "priority": 5
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "new-uuid-here",
    "label": "My New Node",
    "type": "custom_type",
    "properties": {"custom_field": "value", "priority": 5},
    "created_at": "2024-01-01T12:00:00"
  },
  "message": "Node created successfully"
}
```

#### `DELETE /api/graph/nodes/{node_id}`

Delete a node and all its associated edges.

**URL:** `http://localhost:8000/api/graph/nodes/{node_id}`

**Response:**
```json
{
  "success": true,
  "message": "Node {node_id} deleted successfully"
}
```

### Edge Operations

#### `GET /api/graph/edges`

Get all edges in the graph.

**URL:** `http://localhost:8000/api/graph/edges`

**Response:**
```json
{
  "success": true,
  "data": {
    "edges": [...],
    "count": 15
  },
  "message": "Edges retrieved successfully"
}
```

#### `GET /api/graph/edges/{edge_id}`

Get a specific edge by ID.

**URL:** `http://localhost:8000/api/graph/edges/{edge_id}`

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "edge-uuid-here",
    "source": "source-node-uuid",
    "target": "target-node-uuid",
    "label": "Edge Label",
    "type": "relation",
    "properties": {"weight": 1},
    "created_at": "2024-01-01T12:00:00"
  },
  "message": "Edge retrieved successfully"
}
```

#### `POST /api/graph/edges`

Create a new edge between two nodes.

**URL:** `http://localhost:8000/api/graph/edges`

**Request Body:**
```json
{
  "source_id": "source-node-uuid",
  "target_id": "target-node-uuid",
  "label": "Connection",
  "edge_type": "relation",
  "properties": {
    "weight": 10,
    "direction": "forward"
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "new-edge-uuid",
    "source": "source-node-uuid",
    "target": "target-node-uuid",
    "label": "Connection",
    "type": "relation",
    "properties": {"weight": 10, "direction": "forward"},
    "created_at": "2024-01-01T12:00:00"
  },
  "message": "Edge created successfully"
}
```

#### `DELETE /api/graph/edges/{edge_id}`

Delete an edge.

**URL:** `http://localhost:8000/api/graph/edges/{edge_id}`

**Response:**
```json
{
  "success": true,
  "message": "Edge {edge_id} deleted successfully"
}
```

## 🔄 Process Flow

```
┌─────────────┐
│  Frontend   │
│ Application │
└──────┬──────┘
       │ HTTP Request (JSON)
       │
       ▼
┌─────────────┐
│ API Gateway │  ← FastAPI Application
│  (routes)   │
└──────┬──────┘
       │
       │ Calls
       ▼
┌─────────────┐
│   Graph     │  ← GraphGenerator Instance
│  Manager    │
└──────┬──────┘
       │
       │ Returns
       ▼
┌─────────────┐
│   Graph     │
│   Data      │
└──────┬──────┘
       │
       │ JSON Response
       ▼
┌─────────────┐
│  Frontend   │
│ Application │
└─────────────┘
```

### Detailed Flow

1. **Frontend Request**: Frontend sends HTTP request to API Gateway endpoint
2. **Route Handler**: FastAPI route handler receives and validates the request
3. **Graph Manager**: Route handler calls GraphGenerator methods
4. **Data Processing**: GraphGenerator processes the request and returns graph data
5. **JSON Response**: API Gateway formats the response as JSON and returns to frontend

## 💻 Frontend Integration

### JavaScript/TypeScript Example

```javascript
const API_BASE_URL = 'http://localhost:8000/api';

// Generate a graph
async function generateGraph(numNodes = 10, numEdges = 15) {
  const response = await fetch(`${API_BASE_URL}/graph/generate`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      num_nodes: numNodes,
      num_edges: numEdges,
    }),
  });
  
  const data = await response.json();
  return data;
}

// Get the current graph
async function getGraph() {
  const response = await fetch(`${API_BASE_URL}/graph`);
  const data = await response.json();
  return data;
}

// Get all nodes
async function getNodes() {
  const response = await fetch(`${API_BASE_URL}/graph/nodes`);
  const data = await response.json();
  return data.data.nodes;
}

// Create a node
async function createNode(label, nodeType = 'default', properties = {}) {
  const response = await fetch(`${API_BASE_URL}/graph/nodes`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      label,
      node_type: nodeType,
      properties,
    }),
  });
  
  const data = await response.json();
  return data;
}

// Create an edge
async function createEdge(sourceId, targetId, label = '', edgeType = 'default') {
  const response = await fetch(`${API_BASE_URL}/graph/edges`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      source_id: sourceId,
      target_id: targetId,
      label,
      edge_type: edgeType,
    }),
  });
  
  const data = await response.json();
  return data;
}

// Delete a node
async function deleteNode(nodeId) {
  const response = await fetch(`${API_BASE_URL}/graph/nodes/${nodeId}`, {
    method: 'DELETE',
  });
  
  const data = await response.json();
  return data;
}
```

### React Example

```jsx
import { useState, useEffect } from 'react';

function GraphComponent() {
  const [graph, setGraph] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchGraph();
  }, []);

  const fetchGraph = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/graph');
      const data = await response.json();
      setGraph(data.data);
    } catch (error) {
      console.error('Error fetching graph:', error);
    } finally {
      setLoading(false);
    }
  };

  const generateNewGraph = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/graph/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ num_nodes: 10, num_edges: 15 }),
      });
      const data = await response.json();
      setGraph(data.data);
    } catch (error) {
      console.error('Error generating graph:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div>Loading...</div>;
  if (!graph) return <div>No graph data</div>;

  return (
    <div>
      <button onClick={generateNewGraph}>Generate New Graph</button>
      <h2>Graph Statistics</h2>
      <p>Nodes: {graph.metadata.total_nodes}</p>
      <p>Edges: {graph.metadata.total_edges}</p>
      {/* Render your graph visualization here */}
    </div>
  );
}
```

## 📦 Response Format

All API responses follow a consistent format:

### Success Response

```json
{
  "success": true,
  "data": {
    // Response data here
  },
  "message": "Operation completed successfully"
}
```

### Error Response

```json
{
  "detail": "Error message describing what went wrong"
}
```

HTTP status codes:
- `200 OK`: Successful request
- `400 Bad Request`: Invalid request parameters
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## 🛠️ Development

### Project Dependencies

- **FastAPI**: Web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI
- **Pydantic**: Data validation using Python type annotations
- **graph-manager**: Internal service dependency for graph operations

### Adding New Endpoints

1. Add route handler in `routes.py`
2. Define request/response models using Pydantic
3. Implement business logic using GraphGenerator
4. Return JSON response with consistent format

### CORS Configuration

CORS is currently configured to allow all origins (`allow_origins=["*"]`). For production, update `app.py` to specify actual frontend origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Testing

Test endpoints using:
- **Swagger UI**: http://localhost:8000/docs
- **curl**: Command-line HTTP client
- **Postman**: API testing tool
- **Browser**: For GET requests

## 📝 License

Part of the RestructXAI project.

## 🤝 Contributing

This is an internal service for the RestructXAI project. For contributions, please follow the project's contribution guidelines.

---

**Service Status**: ✅ Active  
**Version**: 0.1.0  
**Last Updated**: 2024

