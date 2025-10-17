"""
PORTUS AI Backend API
FastAPI server for trade intelligence queries
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional
import logging
import os
from agent import PortusAgent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="PORTUS AI API",
    description="Conversational Trade Intelligence Agent for Global Port Coordination",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the PORTUS AI agent
# Check if we should run in offline mode
offline_mode = os.getenv('OFFLINE_MODE', 'false').lower() == 'true'
api_key = os.getenv('OPENAI_API_KEY')

if not api_key and not offline_mode:
    logger.warning("No OpenAI API key found. Running in offline mode.")
    offline_mode = True

agent = PortusAgent(api_key=api_key, offline_mode=offline_mode)

# Pydantic models for request/response
class QueryRequest(BaseModel):
    query: str
    simulate_action: Optional[str] = None

class QueryResponse(BaseModel):
    plan: list[str]
    recommendations: list[Dict[str, Any]]
    sources: list[str]
    explain: str
    simulation_result: Optional[Dict[str, Any]] = None

class HealthResponse(BaseModel):
    status: str
    mode: str
    data_loaded: bool

@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint with API information"""
    return {
        "message": "PORTUS AI - Conversational Trade Intelligence Agent",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    data_loaded = len(agent.data_engine.data) > 0
    return HealthResponse(
        status="healthy",
        mode="offline" if offline_mode else "online",
        data_loaded=data_loaded
    )

@app.post("/api/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """
    Process a natural language trade intelligence query
    
    Example queries:
    - "What's the impact on westbound routes if Singapore hits 95% capacity next week?"
    - "Which perishable cargo needs rerouting if a typhoon hits South China Sea?"
    - "If Europe increases tariffs on electronics, which Asia-Europe vessels should be delayed or rerouted?"
    """
    try:
        logger.info(f"Received query: {request.query}")
        
        # Process the query through the agent
        response = agent.process_query(request.query)
        
        # If simulation is requested, add simulation result
        simulation_result = None
        if request.simulate_action:
            simulation_result = agent.simulate_action(
                request.simulate_action, 
                response
            )
        
        return QueryResponse(
            plan=response.get("plan", []),
            recommendations=response.get("recommendations", []),
            sources=response.get("sources", []),
            explain=response.get("explain", ""),
            simulation_result=simulation_result
        )
        
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/data/{data_type}")
async def get_data(data_type: str, query: Optional[str] = None):
    """
    Get raw data from the data engine
    
    Available data types: vessels, ports, weather, routes, tariffs
    """
    try:
        if data_type == "vessels":
            data = agent.data_engine.search_vessels(query or "")
        elif data_type == "ports":
            data = agent.data_engine.search_ports(query or "")
        elif data_type == "weather":
            data = agent.data_engine.search_weather(query or "")
        elif data_type == "routes":
            data = agent.data_engine.search_routes(query or "")
        elif data_type == "tariffs":
            data = agent.data_engine.search_tariffs(query or "")
        else:
            raise HTTPException(status_code=400, detail=f"Unknown data type: {data_type}")
        
        return data.to_dict('records')
        
    except Exception as e:
        logger.error(f"Error retrieving data: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/impact-analysis/{scenario}")
async def get_impact_analysis(scenario: str):
    """
    Get impact analysis for a specific scenario
    """
    try:
        analysis = agent.data_engine.get_impact_analysis(scenario)
        return analysis
        
    except Exception as e:
        logger.error(f"Error in impact analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment or default to 8000
    port = int(os.getenv('PORT', 8000))
    
    logger.info(f"Starting PORTUS AI API server on port {port}")
    logger.info(f"Running in {'offline' if offline_mode else 'online'} mode")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True,
        log_level="info"
    )
