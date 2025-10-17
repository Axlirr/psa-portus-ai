# 🚢 PORTUS AI - Conversational Trade Intelligence Agent

**Hackathon:** PSA Code Sprint 2025  
**Track:** Theme 2 – Network Insights: Conversational AI for Global Coordination

## 🎯 Overview

PORTUS AI is a multi-modal conversational agent that empowers global port and logistics managers to make real-time, AI-driven coordination decisions during disruptions to global trade. It combines structured data retrieval, LLM-driven reasoning, and simulation tools to recommend actionable decisions in seconds.

### 🧠 Unique Strengths

- **Real-time Decision Support**: Provides immediate recommendations for trade disruptions
- **What-if Simulations**: Models supply chain scenarios and their impacts
- **Resilience Scoring**: Evaluates trade routes and ports for risk assessment
- **Natural Language Interface**: Chat-based interaction for complex queries
- **Offline Capability**: Functions without real-time data for demos

## 🏗️ Architecture

```
PORTUS AI/
├── backend/           # FastAPI server
│   ├── main.py       # API endpoints
│   ├── agent.py      # LLM orchestration
│   └── data_engine.py # CSV data processing
├── frontend/         # Streamlit UI
│   └── streamlit_app.py
├── data/            # Sample datasets
│   ├── vessels.csv
│   ├── ports.csv
│   ├── weather.csv
│   ├── routes.csv
│   └── tariffs.csv
└── requirements.txt
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd psa-portus-ai

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

```bash
# Copy environment template
cp env.template .env

# Edit .env file with your OpenAI API key
# OPENAI_API_KEY=your_api_key_here
# OFFLINE_MODE=false
```

### 3. Run the Application

```bash
# Terminal 1: Start the backend API
cd backend
python main.py

# Terminal 2: Start the frontend UI
cd frontend
streamlit run streamlit_app.py
```

### 4. Access the Application

- **Frontend UI**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs
- **API Health Check**: http://localhost:8000/health

## 💬 Example Queries

PORTUS AI can handle complex trade intelligence queries such as:

1. **"What's the impact on westbound routes if Singapore hits 95% capacity next week?"**
2. **"Which perishable cargo needs rerouting if a typhoon hits South China Sea?"**
3. **"If Europe increases tariffs on electronics, which Asia-Europe vessels should be delayed or rerouted?"**
4. **"Which ports have low resilience and need review for upcoming weather risk?"**
5. **"If Suez canal is delayed 48 hours, which Asia-Europe shipments should reroute, and how?"**

## 📊 Sample Response

```json
{
  "plan": [
    "Identify affected routes",
    "Check vessels scheduled within delay window",
    "Reroute vessels via Cape of Good Hope if impact > 24h"
  ],
  "recommendations": [
    {
      "action": "reroute vessel V102 via Cape",
      "impact_estimate": "+36h / +8% cost",
      "confidence": 0.78
    }
  ],
  "sources": ["vessels:V102", "weather:Suez-1"],
  "explain": "Due to a storm in Suez, V102 is likely to miss unloading window in Rotterdam. Rerouting adds time but avoids bottleneck."
}
```

## 🔧 API Endpoints

### Core Endpoints

- `POST /api/query` - Process natural language queries
- `GET /api/data/{type}` - Retrieve raw data (vessels, ports, weather, routes, tariffs)
- `GET /api/impact-analysis/{scenario}` - Get impact analysis for scenarios
- `GET /health` - System health check

### Data Types

- `vessels` - Ship information, routes, delays, cargo
- `ports` - Port capacity, resilience, congestion
- `weather` - Weather events and impacts
- `routes` - Shipping routes and alternatives
- `tariffs` - Trade policies and rates

## 🧪 Testing Scenarios

The system supports these test scenarios:

1. **Capacity Constraints**: Singapore port at 95% capacity analysis
2. **Weather Disruptions**: Typhoon impact on perishable cargo
3. **Trade Policy Changes**: Tariff impacts on electronics shipments
4. **Infrastructure Delays**: Suez Canal disruption scenarios

## 🔌 Configuration Options

### Environment Variables

- `OPENAI_API_KEY` - Your OpenAI API key
- `OFFLINE_MODE` - Run without OpenAI API (uses mock responses)
- `PORT` - Backend server port (default: 8000)

### Offline Mode

Set `OFFLINE_MODE=true` in your `.env` file to run without an OpenAI API key. The system will use intelligent mock responses for demos.

## 🛠️ Development

### Adding New Data Sources

1. Add CSV file to `/data` directory
2. Update `DataEngine.load_all_data()` method
3. Add search method in `DataEngine` class
4. Update agent prompts to include new data type

### Extending the Agent

1. Modify system prompts in `agent.py`
2. Add new response parsing logic
3. Implement additional simulation capabilities
4. Update frontend to display new features

## 📈 Future Enhancements

- **Real-time Data Integration**: Connect to live port and vessel tracking APIs
- **Advanced Simulations**: More sophisticated supply chain modeling
- **Multi-modal Input**: Support for images, documents, and voice
- **Collaborative Features**: Multi-user decision making
- **Mobile Interface**: Native mobile app for field operations

## 🤝 Contributing

This project was built for PSA Code Sprint 2025. For contributions:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🏆 Hackathon Submission

**Project:** PORTUS AI - Conversational Trade Intelligence Agent  
**Team:** [Your Team Name]  
**Track:** Theme 2 – Network Insights: Conversational AI for Global Coordination  
**Event:** PSA Code Sprint 2025

---

*Built with ❤️ for global trade intelligence and port coordination*