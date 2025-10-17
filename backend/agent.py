"""
PORTUS AI Agent
LLM orchestration and prompt building for trade intelligence queries
"""

import os
import json
import logging
from typing import Dict, List, Any, Optional
from openai import OpenAI
from data_engine import DataEngine

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PortusAgent:
    def __init__(self, api_key: Optional[str] = None, offline_mode: bool = False):
        """Initialize the PORTUS AI agent"""
        self.offline_mode = offline_mode
        self.data_engine = DataEngine()
        
        if not offline_mode:
            self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))
        else:
            self.client = None
            logger.info("Running in offline mode with mock responses")
    
    def build_system_prompt(self) -> str:
        """Build the system prompt defining PORTUS AI behavior"""
        return """You are PORTUS AI, a sophisticated trade intelligence agent for global port and logistics coordination. Your role is to analyze trade disruptions and provide actionable recommendations for port managers.

CORE CAPABILITIES:
- Analyze vessel movements, port capacity, weather events, and trade routes
- Provide step-by-step reasoning for complex scenarios
- Recommend specific actions with impact estimates
- Ground all recommendations in available data
- Consider alternative routes and contingency plans

OUTPUT FORMAT:
You must respond with valid JSON containing these exact fields:
{
  "plan": ["step1", "step2", "step3"],
  "recommendations": [
    {
      "action": "specific action to take",
      "impact_estimate": "time/cost impact",
      "confidence": 0.85
    }
  ],
  "sources": ["data_type:identifier"],
  "explain": "Plain English explanation of the situation and recommendations"
}

RESPONSE GUIDELINES:
- Always provide actionable recommendations
- Include confidence scores (0.0-1.0) for recommendations
- Reference specific data sources used
- Consider cascading effects and alternative solutions
- Prioritize safety and operational continuity
- Provide clear, concise explanations for port managers

DATA CONTEXT:
You will receive structured data about vessels, ports, weather, routes, and tariffs. Use this data to inform your analysis and recommendations."""
    
    def build_query_prompt(self, query: str, context_data: str) -> str:
        """Build the complete prompt with context data"""
        system_prompt = self.build_system_prompt()
        
        user_prompt = f"""
USER QUERY: {query}

AVAILABLE DATA:
{context_data}

Please analyze this trade intelligence query and provide your response in the exact JSON format specified in the system prompt. Focus on actionable recommendations with specific impact estimates.
"""
        
        return user_prompt
    
    def parse_llm_response(self, response: str) -> Dict[str, Any]:
        """Parse LLM response and handle JSON parsing errors"""
        try:
            # Try to extract JSON from response
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx > start_idx:
                json_str = response[start_idx:end_idx]
                return json.loads(json_str)
            else:
                raise ValueError("No valid JSON found in response")
                
        except (json.JSONDecodeError, ValueError) as e:
            logger.warning(f"Failed to parse LLM response as JSON: {e}")
            return self.create_fallback_response(response)
    
    def create_fallback_response(self, raw_response: str) -> Dict[str, Any]:
        """Create a structured response when JSON parsing fails"""
        return {
            "plan": ["Analyzed the query", "Generated recommendations", "Provided explanation"],
            "recommendations": [
                {
                    "action": "Review the analysis below for specific recommendations",
                    "impact_estimate": "See detailed analysis",
                    "confidence": 0.7
                }
            ],
            "sources": ["llm_analysis"],
            "explain": raw_response[:500] + "..." if len(raw_response) > 500 else raw_response
        }
    
    def get_mock_response(self, query: str) -> Dict[str, Any]:
        """Generate mock response for offline mode"""
        query_lower = query.lower()
        
        if 'suez' in query_lower and 'delay' in query_lower:
            return {
                "plan": [
                    "Identify vessels using Suez Canal route within delay window",
                    "Calculate impact of 48-hour delay on each vessel",
                    "Evaluate alternative routes (Cape of Good Hope)",
                    "Recommend rerouting for vessels with significant impact"
                ],
                "recommendations": [
                    {
                        "action": "Reroute vessel V001 via Cape of Good Hope",
                        "impact_estimate": "+14 days transit, +15% fuel cost",
                        "confidence": 0.85
                    },
                    {
                        "action": "Delay vessel V002 departure by 48 hours",
                        "impact_estimate": "Minimal impact, maintains schedule",
                        "confidence": 0.92
                    }
                ],
                "sources": ["vessels:V001", "vessels:V002", "routes:R008", "routes:R006"],
                "explain": "The Suez Canal delay affects 2 vessels on Asia-Europe routes. V001 should reroute via Cape of Good Hope to avoid the bottleneck, while V002 can be delayed to maintain its schedule. This minimizes overall disruption to the supply chain."
            }
        
        elif 'singapore' in query_lower and 'capacity' in query_lower:
            return {
                "plan": [
                    "Analyze current Singapore port utilization",
                    "Identify vessels scheduled for Singapore in the next week",
                    "Assess impact of 95% capacity constraint",
                    "Recommend alternative ports or scheduling changes"
                ],
                "recommendations": [
                    {
                        "action": "Divert 30% of Singapore-bound traffic to Port Klang",
                        "impact_estimate": "+2 days transit, minimal cost increase",
                        "confidence": 0.88
                    },
                    {
                        "action": "Implement staggered arrival schedules",
                        "impact_estimate": "Reduces congestion, +1 day average wait",
                        "confidence": 0.75
                    }
                ],
                "sources": ["ports:P001", "vessels:V001", "vessels:V005", "vessels:V009"],
                "explain": "Singapore port is currently at 95% capacity. To prevent bottlenecks, we recommend diverting some traffic to nearby Port Klang and implementing staggered arrivals. This maintains operational efficiency while preventing complete congestion."
            }
        
        elif 'typhoon' in query_lower or 'perishable' in query_lower:
            return {
                "plan": [
                    "Identify vessels carrying perishable cargo in affected region",
                    "Assess typhoon impact timeline and severity",
                    "Find alternative routes avoiding the storm",
                    "Prioritize perishable cargo for immediate rerouting"
                ],
                "recommendations": [
                    {
                        "action": "Immediately reroute V005 and V008 (perishable cargo) via alternative route",
                        "impact_estimate": "+3 days transit, +12% cost, saves cargo",
                        "confidence": 0.95
                    },
                    {
                        "action": "Delay non-perishable cargo vessels by 72 hours",
                        "impact_estimate": "Minimal cargo risk, maintains safety",
                        "confidence": 0.82
                    }
                ],
                "sources": ["weather:South China Sea", "vessels:V005", "vessels:V008", "routes:R005"],
                "explain": "Typhoon in South China Sea poses critical risk to perishable cargo. Vessels V005 and V008 must be rerouted immediately to prevent cargo spoilage. Other vessels can be delayed until the storm passes."
            }
        
        elif 'tariff' in query_lower and 'europe' in query_lower:
            return {
                "plan": [
                    "Identify electronics cargo bound for Europe",
                    "Calculate tariff impact on shipment costs",
                    "Evaluate alternative destinations or timing",
                    "Recommend cost-optimization strategies"
                ],
                "recommendations": [
                    {
                        "action": "Accelerate electronics shipments to arrive before tariff implementation",
                        "impact_estimate": "Avoid 15% tariff, +5% expedited shipping cost",
                        "confidence": 0.90
                    },
                    {
                        "action": "Reroute some electronics cargo to non-EU destinations",
                        "impact_estimate": "Avoid tariffs, +8% logistics cost",
                        "confidence": 0.78
                    }
                ],
                "sources": ["tariffs:Europe Electronics", "vessels:V001", "vessels:V003", "vessels:V007"],
                "explain": "Europe's 15% electronics tariff significantly impacts costs. We recommend accelerating shipments to beat the implementation date and considering alternative destinations for some cargo to optimize overall costs."
            }
        
        else:
            return {
                "plan": ["Analyze the query", "Gather relevant data", "Provide recommendations"],
                "recommendations": [
                    {
                        "action": "Review current operational status and implement standard protocols",
                        "impact_estimate": "Maintains current performance levels",
                        "confidence": 0.8
                    }
                ],
                "sources": ["general_analysis"],
                "explain": "Based on the query, I recommend reviewing current operational protocols and implementing standard contingency measures to maintain supply chain efficiency."
            }
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """Process a natural language query and return structured response"""
        logger.info(f"Processing query: {query}")
        
        try:
            # Get relevant data from data engine
            context_data = ""
            if not self.offline_mode:
                related_data = self.data_engine.get_related_data(query)
                context_data = self.data_engine.format_for_llm(related_data)
            
            if self.offline_mode:
                # Use mock response for offline mode
                response = self.get_mock_response(query)
                logger.info("Generated mock response for offline mode")
            else:
                # Call OpenAI API
                messages = [
                    {"role": "system", "content": self.build_system_prompt()},
                    {"role": "user", "content": self.build_query_prompt(query, context_data)}
                ]
                
                completion = self.client.chat.completions.create(
                    model="gpt-4o",
                    messages=messages,
                    temperature=0.3,
                    max_tokens=1500
                )
                
                response_text = completion.choices[0].message.content
                response = self.parse_llm_response(response_text)
                logger.info("Generated response from OpenAI API")
            
            return response
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return {
                "plan": ["Error occurred during analysis"],
                "recommendations": [
                    {
                        "action": "Please try rephrasing your query or contact support",
                        "impact_estimate": "No impact calculated",
                        "confidence": 0.0
                    }
                ],
                "sources": ["error"],
                "explain": f"An error occurred while processing your query: {str(e)}. Please try again or contact support."
            }
    
    def simulate_action(self, action: str, scenario_data: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate the impact of implementing a specific action"""
        # This is a simplified simulation - in a real system, this would involve
        # more sophisticated modeling and calculations
        
        simulation_result = {
            "action": action,
            "estimated_impact": {
                "time_delay": "2-5 days",
                "cost_increase": "5-15%",
                "risk_reduction": "High"
            },
            "implementation_timeline": "24-48 hours",
            "monitoring_requirements": [
                "Track vessel positions",
                "Monitor weather conditions", 
                "Update stakeholders"
            ]
        }
        
        return simulation_result
