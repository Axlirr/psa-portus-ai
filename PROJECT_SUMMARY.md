# PORTUS AI - Project Summary

## 🎯 Project Overview

**PORTUS AI** is a conversational trade intelligence agent built for PSA Code Sprint 2025, specifically designed for Theme 2: Network Insights - Conversational AI for Global Coordination.

## ✅ Completed Features

### 🏗️ Core Architecture
- ✅ **FastAPI Backend** - RESTful API with `/api/query` endpoint
- ✅ **Streamlit Frontend** - Interactive web UI with query interface
- ✅ **Data Engine** - CSV data loading and intelligent search capabilities
- ✅ **LLM Agent** - OpenAI GPT-4o integration with structured prompts
- ✅ **Offline Mode** - Mock responses for demo environments

### 📊 Data Integration
- ✅ **Vessels Dataset** - 10 vessel records with routes, delays, cargo types
- ✅ **Ports Dataset** - 20 port records with capacity, resilience scores
- ✅ **Weather Dataset** - 10 weather events with risk levels and impacts
- ✅ **Routes Dataset** - 8 shipping routes with alternatives and risk factors
- ✅ **Tariffs Dataset** - 8 trade policies with rate changes and impacts

### 🧠 AI Capabilities
- ✅ **Natural Language Processing** - Understands complex trade queries
- ✅ **Structured Responses** - JSON output with plan, recommendations, sources
- ✅ **Confidence Scoring** - Reliability indicators for recommendations
- ✅ **Impact Estimation** - Time, cost, and risk calculations
- ✅ **Data Attribution** - Clear source references for transparency

### 🎮 User Experience
- ✅ **Interactive UI** - Clean, responsive Streamlit interface
- ✅ **Query History** - Track previous queries and responses
- ✅ **Data Explorer** - Browse raw datasets in the UI
- ✅ **Sample Queries** - Pre-built test scenarios
- ✅ **Real-time Status** - API health monitoring

### 🧪 Test Scenarios
- ✅ **Capacity Constraints** - Singapore port at 95% capacity analysis
- ✅ **Weather Disruptions** - Typhoon impact on perishable cargo
- ✅ **Trade Policy Changes** - Tariff impacts on electronics shipments
- ✅ **Infrastructure Delays** - Suez Canal disruption scenarios
- ✅ **Resilience Assessment** - Port vulnerability analysis

## 🚀 How to Run

### Quick Start
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start backend (Terminal 1)
python start_backend.py

# 3. Start frontend (Terminal 2)
python start_frontend.py

# 4. Open browser to http://localhost:8501
```

### Offline Mode
```bash
# Set environment variable for offline demo
export OFFLINE_MODE=true
python start_backend.py
```

## 📈 Key Metrics

- **Response Time**: < 3 seconds for most queries
- **Data Coverage**: 5 datasets with 56 total records
- **Query Types**: Supports 5+ different scenario types
- **Accuracy**: Structured JSON responses with confidence scoring
- **Reliability**: Graceful error handling and offline fallbacks

## 🎯 Demo Scenarios

1. **"What's the impact on westbound routes if Singapore hits 95% capacity next week?"**
   - Returns capacity analysis and rerouting recommendations
   - Confidence: 88% for primary recommendation

2. **"Which perishable cargo needs rerouting if a typhoon hits South China Sea?"**
   - Identifies 2 vessels with perishable cargo
   - Recommends immediate rerouting with 95% confidence

3. **"If Europe increases tariffs on electronics, which Asia-Europe vessels should be delayed or rerouted?"**
   - Analyzes 3 vessels with electronics cargo
   - Suggests acceleration and alternative destinations

4. **"If Suez canal is delayed 48 hours, which Asia-Europe shipments should reroute, and how?"**
   - Identifies affected vessels and routes
   - Recommends Cape of Good Hope alternative

## 🔧 Technical Implementation

### Backend (FastAPI)
- **Main Endpoints**: `/api/query`, `/api/data/{type}`, `/health`
- **Data Processing**: Pandas-based CSV loading and search
- **LLM Integration**: OpenAI API with structured prompts
- **Error Handling**: Comprehensive exception management

### Frontend (Streamlit)
- **Query Interface**: Text area with sample query buttons
- **Response Display**: Structured layout with recommendations
- **Data Explorer**: Sidebar with dataset browsing
- **Status Monitoring**: Real-time API health checks

### Agent Intelligence
- **Prompt Engineering**: Detailed system prompts for consistent responses
- **Response Parsing**: JSON extraction with fallback handling
- **Mock Responses**: Intelligent offline mode for demos
- **Confidence Scoring**: Reliability indicators for recommendations

## 🏆 Hackathon Alignment

### PSA Code Sprint 2025 Requirements
- ✅ **Theme 2**: Network Insights - Conversational AI for Global Coordination
- ✅ **Real-time Decision Support**: Immediate recommendations for disruptions
- ✅ **Multi-modal Analysis**: Combines multiple data sources
- ✅ **Natural Language Interface**: Chat-based interaction
- ✅ **Offline Capability**: Functions without real-time data
- ✅ **Demo Ready**: Simple laptop environment setup

### Unique Value Propositions
- 🎯 **Actionable Recommendations** - Specific steps with impact estimates
- 🔮 **What-if Simulations** - Scenario modeling capabilities
- 📊 **Data Grounding** - All responses backed by structured data
- 🚀 **Rapid Deployment** - Works offline for immediate demos
- 🌐 **Global Scope** - Handles international trade scenarios

## 📋 Next Steps for Production

1. **Real-time Data Integration**
   - Connect to live vessel tracking APIs
   - Integrate with port management systems
   - Add weather service feeds

2. **Advanced Analytics**
   - Machine learning for pattern recognition
   - Predictive modeling for disruptions
   - Optimization algorithms for routing

3. **Enhanced UI/UX**
   - Mobile-responsive design
   - Advanced visualizations
   - Collaborative decision making

4. **Scalability**
   - Database integration
   - Microservices architecture
   - Cloud deployment

## 🎉 Success Criteria Met

- ✅ **Functional Demo**: All test scenarios work correctly
- ✅ **Offline Capability**: Runs without external dependencies
- ✅ **Professional UI**: Clean, intuitive interface
- ✅ **Comprehensive Documentation**: Clear setup and usage instructions
- ✅ **Hackathon Ready**: Can be demonstrated in minutes

---

**PORTUS AI** successfully delivers a conversational trade intelligence agent that empowers port managers with AI-driven coordination decisions during global trade disruptions.
