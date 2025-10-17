"""
PORTUS AI Frontend
Streamlit UI for trade intelligence queries
"""

import streamlit as st
import requests
import json
import pandas as pd
from typing import Dict, Any, List
import time

# Page configuration
st.set_page_config(
    page_title="PORTUS AI - Trade Intelligence",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API configuration
API_BASE_URL = "http://localhost:8000"

# Initialize session state
if 'query_history' not in st.session_state:
    st.session_state.query_history = []
if 'api_status' not in st.session_state:
    st.session_state.api_status = "unknown"

def check_api_status():
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            st.session_state.api_status = "healthy"
            return data
        else:
            st.session_state.api_status = "unhealthy"
            return None
    except requests.exceptions.RequestException:
        st.session_state.api_status = "unreachable"
        return None

def send_query(query: str, simulate_action: str = None) -> Dict[str, Any]:
    """Send query to the API"""
    try:
        payload = {"query": query}
        if simulate_action:
            payload["simulate_action"] = simulate_action
        
        response = requests.post(
            f"{API_BASE_URL}/api/query",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error: {e}")
        return None

def display_recommendation(recommendation: Dict[str, Any], index: int):
    """Display a single recommendation with styling"""
    with st.container():
        col1, col2, col3 = st.columns([3, 2, 1])
        
        with col1:
            st.write(f"**Action {index + 1}:** {recommendation.get('action', 'No action specified')}")
        
        with col2:
            st.write(f"**Impact:** {recommendation.get('impact_estimate', 'Not specified')}")
        
        with col3:
            confidence = recommendation.get('confidence', 0)
            if confidence >= 0.8:
                st.success(f"Confidence: {confidence:.0%}")
            elif confidence >= 0.6:
                st.warning(f"Confidence: {confidence:.0%}")
            else:
                st.error(f"Confidence: {confidence:.0%}")

def display_response(response: Dict[str, Any]):
    """Display the API response in a structured way"""
    if not response:
        return
    
    # Main explanation
    st.markdown("### 📋 Analysis & Explanation")
    st.info(response.get('explain', 'No explanation provided'))
    
    # Action plan
    if response.get('plan'):
        st.markdown("### 🎯 Action Plan")
        for i, step in enumerate(response['plan'], 1):
            st.write(f"{i}. {step}")
    
    # Recommendations
    if response.get('recommendations'):
        st.markdown("### 💡 Recommendations")
        for i, rec in enumerate(response['recommendations']):
            display_recommendation(rec, i)
    
    # Sources
    if response.get('sources'):
        st.markdown("### 📊 Data Sources")
        for source in response['sources']:
            st.code(source)
    
    # Simulation result
    if response.get('simulation_result'):
        st.markdown("### 🔮 Simulation Results")
        sim = response['simulation_result']
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Time Delay", sim['estimated_impact']['time_delay'])
        with col2:
            st.metric("Cost Increase", sim['estimated_impact']['cost_increase'])
        with col3:
            st.metric("Risk Reduction", sim['estimated_impact']['risk_reduction'])
        
        st.write(f"**Implementation Timeline:** {sim['implementation_timeline']}")
        st.write("**Monitoring Requirements:**")
        for req in sim['monitoring_requirements']:
            st.write(f"• {req}")

def display_sample_queries():
    """Display sample queries for quick testing"""
    st.markdown("### 🧪 Sample Queries")
    
    sample_queries = [
        "What's the impact on westbound routes if Singapore hits 95% capacity next week?",
        "Which perishable cargo needs rerouting if a typhoon hits South China Sea?",
        "If Europe increases tariffs on electronics, which Asia-Europe vessels should be delayed or rerouted?",
        "Which ports have low resilience and need review for upcoming weather risk?",
        "If Suez canal is delayed 48 hours, which Asia-Europe shipments should reroute, and how?"
    ]
    
    for query in sample_queries:
        if st.button(f"Try: {query[:50]}...", key=f"sample_{hash(query)}"):
            st.session_state.sample_query = query
            st.rerun()

def main():
    """Main Streamlit application"""
    
    # Header
    st.title("🚢 PORTUS AI - Trade Intelligence Agent")
    st.markdown("*Conversational AI for Global Port Coordination*")
    
    # Check API status
    api_status = check_api_status()
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 System Status")
        
        if st.session_state.api_status == "healthy":
            st.success("✅ API Connected")
            st.write(f"**Mode:** {api_status['mode'].title()}")
            st.write(f"**Data Loaded:** {'✅' if api_status['data_loaded'] else '❌'}")
        elif st.session_state.api_status == "unhealthy":
            st.error("❌ API Unhealthy")
        else:
            st.error("❌ API Unreachable")
            st.info("Make sure the backend is running on port 8000")
        
        st.header("📚 Sample Queries")
        display_sample_queries()
        
        st.header("📊 Data Explorer")
        data_type = st.selectbox(
            "Select data type",
            ["vessels", "ports", "weather", "routes", "tariffs"]
        )
        
        if st.button("View Data"):
            try:
                response = requests.get(f"{API_BASE_URL}/api/data/{data_type}")
                if response.status_code == 200:
                    data = response.json()
                    df = pd.DataFrame(data)
                    st.dataframe(df)
                else:
                    st.error(f"Failed to load {data_type} data")
            except requests.exceptions.RequestException:
                st.error("Cannot connect to API")
    
    # Main content area
    if st.session_state.api_status != "healthy":
        st.error("⚠️ Backend API is not available. Please start the backend server first.")
        st.code("cd backend && python main.py")
        return
    
    # Query input
    st.header("💬 Ask PORTUS AI")
    
    # Use sample query if selected
    default_query = st.session_state.get('sample_query', '')
    if 'sample_query' in st.session_state:
        del st.session_state.sample_query
    
    query = st.text_area(
        "Enter your trade intelligence query:",
        value=default_query,
        height=100,
        placeholder="e.g., What's the impact on westbound routes if Singapore hits 95% capacity next week?"
    )
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        simulate_action = st.text_input(
            "Simulate specific action (optional):",
            placeholder="e.g., approve reroute of vessel V001"
        )
    
    with col2:
        st.write("")  # Spacing
        if st.button("🚀 Submit Query", type="primary", use_container_width=True):
            if query.strip():
                with st.spinner("PORTUS AI is analyzing your query..."):
                    response = send_query(query, simulate_action if simulate_action.strip() else None)
                    
                    if response:
                        # Add to history
                        st.session_state.query_history.append({
                            'timestamp': time.time(),
                            'query': query,
                            'simulate_action': simulate_action,
                            'response': response
                        })
                        
                        # Display response
                        display_response(response)
                    else:
                        st.error("Failed to get response from PORTUS AI")
            else:
                st.warning("Please enter a query")
    
    # Query history
    if st.session_state.query_history:
        st.header("📜 Query History")
        
        for i, entry in enumerate(reversed(st.session_state.query_history[-5:])):  # Show last 5
            with st.expander(f"Query {len(st.session_state.query_history) - i}: {entry['query'][:60]}..."):
                st.write(f"**Query:** {entry['query']}")
                if entry['simulate_action']:
                    st.write(f"**Simulation:** {entry['simulate_action']}")
                display_response(entry['response'])
        
        if st.button("Clear History"):
            st.session_state.query_history = []
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**PORTUS AI** - Built for PSA Code Sprint 2025 | "
        "Theme 2: Network Insights - Conversational AI for Global Coordination"
    )

if __name__ == "__main__":
    main()
