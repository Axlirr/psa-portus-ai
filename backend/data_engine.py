"""
Data Engine for PORTUS AI
Handles CSV data loading and retrieval for trade intelligence queries
"""

import pandas as pd
import os
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataEngine:
    def __init__(self, data_dir: str = None):
        """Initialize the data engine with CSV data loading"""
        if data_dir is None:
            # Try to find data directory relative to this file
            import os
            current_dir = os.path.dirname(os.path.abspath(__file__))
            self.data_dir = os.path.join(os.path.dirname(current_dir), "data")
        else:
            self.data_dir = data_dir
        self.data: Dict[str, pd.DataFrame] = {}
        self.load_all_data()
    
    def load_all_data(self):
        """Load all CSV files into memory"""
        csv_files = {
            'vessels': 'vessels.csv',
            'ports': 'ports.csv', 
            'weather': 'weather.csv',
            'routes': 'routes.csv',
            'tariffs': 'tariffs.csv'
        }
        
        for data_type, filename in csv_files.items():
            try:
                filepath = os.path.join(self.data_dir, filename)
                if os.path.exists(filepath):
                    self.data[data_type] = pd.read_csv(filepath)
                    logger.info(f"Loaded {len(self.data[data_type])} records from {filename}")
                else:
                    logger.warning(f"File not found: {filepath}")
                    self.data[data_type] = pd.DataFrame()
            except Exception as e:
                logger.error(f"Error loading {filename}: {e}")
                self.data[data_type] = pd.DataFrame()
    
    def search_vessels(self, query: str, filters: Dict[str, Any] = None) -> pd.DataFrame:
        """Search vessels based on query and filters"""
        if 'vessels' not in self.data:
            return pd.DataFrame()
        
        df = self.data['vessels'].copy()
        
        # Apply text search across relevant columns
        if query:
            search_columns = ['vessel_id', 'route', 'origin', 'destination', 'cargo_type', 'status']
            mask = pd.Series([False] * len(df))
            for col in search_columns:
                if col in df.columns:
                    mask |= df[col].str.contains(query, case=False, na=False)
            df = df[mask]
        
        # Apply additional filters
        if filters:
            for key, value in filters.items():
                if key in df.columns and value is not None:
                    if isinstance(value, str):
                        df = df[df[key].str.contains(value, case=False, na=False)]
                    else:
                        df = df[df[key] == value]
        
        return df
    
    def search_ports(self, query: str, filters: Dict[str, Any] = None) -> pd.DataFrame:
        """Search ports based on query and filters"""
        if 'ports' not in self.data:
            return pd.DataFrame()
        
        df = self.data['ports'].copy()
        
        if query:
            search_columns = ['port_id', 'name', 'region']
            mask = pd.Series([False] * len(df))
            for col in search_columns:
                if col in df.columns:
                    mask |= df[col].str.contains(query, case=False, na=False)
            df = df[mask]
        
        if filters:
            for key, value in filters.items():
                if key in df.columns and value is not None:
                    if isinstance(value, str):
                        df = df[df[key].str.contains(value, case=False, na=False)]
                    else:
                        df = df[df[key] == value]
        
        return df
    
    def search_weather(self, query: str, filters: Dict[str, Any] = None) -> pd.DataFrame:
        """Search weather events based on query and filters"""
        if 'weather' not in self.data:
            return pd.DataFrame()
        
        df = self.data['weather'].copy()
        
        if query:
            search_columns = ['region', 'event', 'risk_level', 'impact']
            mask = pd.Series([False] * len(df))
            for col in search_columns:
                if col in df.columns:
                    mask |= df[col].str.contains(query, case=False, na=False)
            df = df[mask]
        
        if filters:
            for key, value in filters.items():
                if key in df.columns and value is not None:
                    if isinstance(value, str):
                        df = df[df[key].str.contains(value, case=False, na=False)]
                    else:
                        df = df[df[key] == value]
        
        return df
    
    def search_routes(self, query: str, filters: Dict[str, Any] = None) -> pd.DataFrame:
        """Search routes based on query and filters"""
        if 'routes' not in self.data:
            return pd.DataFrame()
        
        df = self.data['routes'].copy()
        
        if query:
            search_columns = ['route_id', 'name', 'alternative_routes', 'risk_factors']
            mask = pd.Series([False] * len(df))
            for col in search_columns:
                if col in df.columns:
                    mask |= df[col].str.contains(query, case=False, na=False)
            df = df[mask]
        
        if filters:
            for key, value in filters.items():
                if key in df.columns and value is not None:
                    if isinstance(value, str):
                        df = df[df[key].str.contains(value, case=False, na=False)]
                    else:
                        df = df[df[key] == value]
        
        return df
    
    def search_tariffs(self, query: str, filters: Dict[str, Any] = None) -> pd.DataFrame:
        """Search tariffs based on query and filters"""
        if 'tariffs' not in self.data:
            return pd.DataFrame()
        
        df = self.data['tariffs'].copy()
        
        if query:
            search_columns = ['region', 'policy_type', 'affected_cargo', 'impact_level']
            mask = pd.Series([False] * len(df))
            for col in search_columns:
                if col in df.columns:
                    mask |= df[col].str.contains(query, case=False, na=False)
            df = df[mask]
        
        if filters:
            for key, value in filters.items():
                if key in df.columns and value is not None:
                    if isinstance(value, str):
                        df = df[df[key].str.contains(value, case=False, na=False)]
                    else:
                        df = df[df[key] == value]
        
        return df
    
    def get_related_data(self, query: str) -> Dict[str, pd.DataFrame]:
        """Get relevant data from all datasets based on query"""
        results = {}
        
        # Search across all datasets
        results['vessels'] = self.search_vessels(query)
        results['ports'] = self.search_ports(query)
        results['weather'] = self.search_weather(query)
        results['routes'] = self.search_routes(query)
        results['tariffs'] = self.search_tariffs(query)
        
        return results
    
    def get_impact_analysis(self, scenario: str) -> Dict[str, Any]:
        """Analyze potential impacts based on scenario description"""
        # This is a simplified impact analysis - in a real system, 
        # this would involve more sophisticated modeling
        
        analysis = {
            'affected_vessels': [],
            'affected_ports': [],
            'route_alternatives': [],
            'cost_impacts': [],
            'time_impacts': []
        }
        
        # Parse common scenario keywords
        if 'suez' in scenario.lower():
            # Find vessels using Suez Canal route
            suez_vessels = self.search_vessels('', {'route': 'Asia-Europe'})
            analysis['affected_vessels'] = suez_vessels.to_dict('records')
            
            # Find alternative route
            cape_route = self.search_routes('Cape of Good Hope')
            if not cape_route.empty:
                analysis['route_alternatives'] = cape_route.to_dict('records')
        
        if 'singapore' in scenario.lower() and 'capacity' in scenario.lower():
            # Find Singapore port data
            singapore_port = self.search_ports('Singapore')
            if not singapore_port.empty:
                analysis['affected_ports'] = singapore_port.to_dict('records')
        
        if 'typhoon' in scenario.lower() or 'storm' in scenario.lower():
            # Find weather events
            weather_events = self.search_weather('', {'risk_level': 'extreme'})
            analysis['weather_events'] = weather_events.to_dict('records')
        
        return analysis
    
    def format_for_llm(self, data_dict: Dict[str, pd.DataFrame]) -> str:
        """Format data for LLM consumption"""
        formatted_data = []
        
        for data_type, df in data_dict.items():
            if not df.empty:
                formatted_data.append(f"\n=== {data_type.upper()} DATA ===")
                formatted_data.append(df.to_string(index=False))
        
        return "\n".join(formatted_data)
