"""
Data Processing Module for Independence-Driven Data Modeling

This module handles data loading, preprocessing, and dependency detection
for analyzing political networks and corruption-prone systems.
"""

import pandas as pd
import numpy as np
import networkx as nx
from typing import Dict, List, Tuple, Optional, Any, Union
import json
import csv
from pathlib import Path
from app.models.independence_framework import IndependenceModel, Entity


class DataProcessor:
    """Handles data loading and preprocessing for independence analysis"""
    
    def __init__(self):
        self.raw_data = None
        self.entities_data = {}
        self.relationships_data = []
        self.model = None
    
    def load_csv_data(self, entities_file: str, relationships_file: Optional[str] = None) -> bool:
        """
        Load data from CSV files
        
        Args:
            entities_file: Path to CSV file containing entity data
            relationships_file: Optional path to CSV file containing relationship data
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Load entities data
            entities_df = pd.read_csv(entities_file)
            
            # Validate required columns
            if 'id' not in entities_df.columns or 'name' not in entities_df.columns:
                raise ValueError("Entities file must contain 'id' and 'name' columns")
            
            # Convert to dictionary format
            self.entities_data = {}
            for _, row in entities_df.iterrows():
                entity_id = str(row['id'])
                entity_data = {
                    'name': row['name'],
                    'attributes': {col: row[col] for col in entities_df.columns 
                                 if col not in ['id', 'name']}
                }
                self.entities_data[entity_id] = entity_data
            
            # Load relationships if provided
            if relationships_file and Path(relationships_file).exists():
                relationships_df = pd.read_csv(relationships_file)
                
                # Validate relationship columns
                required_cols = ['source', 'target']
                if not all(col in relationships_df.columns for col in required_cols):
                    raise ValueError("Relationships file must contain 'source' and 'target' columns")
                
                self.relationships_data = []
                for _, row in relationships_df.iterrows():
                    relationship = {
                        'source': str(row['source']),
                        'target': str(row['target']),
                        'weight': float(row.get('weight', 1.0)),
                        'type': row.get('type', 'dependency')
                    }
                    self.relationships_data.append(relationship)
            
            return True
            
        except Exception as e:
            print(f"Error loading CSV data: {e}")
            return False
    
    def load_json_data(self, file_path: str) -> bool:
        """
        Load data from JSON file
        
        Expected format:
        {
            "entities": [
                {"id": "1", "name": "Entity1", "attribute1": value1, ...},
                ...
            ],
            "relationships": [
                {"source": "1", "target": "2", "weight": 0.8, "type": "family"},
                ...
            ]
        }
        
        Args:
            file_path: Path to JSON file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Process entities
            if 'entities' in data:
                self.entities_data = {}
                for entity in data['entities']:
                    entity_id = str(entity['id'])
                    entity_data = {
                        'name': entity['name'],
                        'attributes': {k: v for k, v in entity.items() 
                                     if k not in ['id', 'name']}
                    }
                    self.entities_data[entity_id] = entity_data
            
            # Process relationships
            if 'relationships' in data:
                self.relationships_data = []
                for rel in data['relationships']:
                    relationship = {
                        'source': str(rel['source']),
                        'target': str(rel['target']),
                        'weight': float(rel.get('weight', 1.0)),
                        'type': rel.get('type', 'dependency')
                    }
                    self.relationships_data.append(relationship)
            
            return True
            
        except Exception as e:
            print(f"Error loading JSON data: {e}")
            return False
    
    def detect_family_dependencies(self, family_attribute: str = 'family_name') -> List[Dict]:
        """
        Detect family-based dependencies from entity attributes
        
        Args:
            family_attribute: Name of the attribute containing family information
            
        Returns:
            List of detected family relationships
        """
        family_relationships = []
        
        # Group entities by family
        families = {}
        for entity_id, entity_data in self.entities_data.items():
            family_name = entity_data['attributes'].get(family_attribute)
            if family_name:
                if family_name not in families:
                    families[family_name] = []
                families[family_name].append(entity_id)
        
        # Create family dependency relationships
        for family_name, members in families.items():
            if len(members) > 1:
                # Assume older/first member influences others
                # This is a simplified heuristic
                influencer = members[0]  # Could be improved with birth_year, etc.
                
                for member in members[1:]:
                    relationship = {
                        'source': influencer,
                        'target': member,
                        'weight': 0.8,  # High family influence
                        'type': 'family'
                    }
                    family_relationships.append(relationship)
        
        return family_relationships
    
    def detect_institutional_dependencies(self, institution_attribute: str = 'institution') -> List[Dict]:
        """
        Detect institution-based dependencies from entity attributes
        
        Args:
            institution_attribute: Name of the attribute containing institutional information
            
        Returns:
            List of detected institutional relationships
        """
        institutional_relationships = []
        
        # Group entities by institution
        institutions = {}
        for entity_id, entity_data in self.entities_data.items():
            institution = entity_data['attributes'].get(institution_attribute)
            if institution:
                if institution not in institutions:
                    institutions[institution] = []
                institutions[institution].append(entity_id)
        
        # Create institutional dependency relationships
        for institution_name, members in institutions.items():
            if len(members) > 1:
                # Create connections between institutional members
                for i, member1 in enumerate(members):
                    for member2 in members[i+1:]:
                        # Bidirectional institutional influence
                        relationship1 = {
                            'source': member1,
                            'target': member2,
                            'weight': 0.6,  # Moderate institutional influence
                            'type': 'institutional'
                        }
                        relationship2 = {
                            'source': member2,
                            'target': member1,
                            'weight': 0.6,
                            'type': 'institutional'
                        }
                        institutional_relationships.extend([relationship1, relationship2])
        
        return institutional_relationships
    
    def detect_power_dependencies(self, power_attributes: List[str] = None) -> List[Dict]:
        """
        Detect power-based dependencies from entity attributes
        
        Args:
            power_attributes: List of attributes that indicate power/influence
            
        Returns:
            List of detected power relationships
        """
        if power_attributes is None:
            power_attributes = ['position_level', 'years_in_office', 'budget_control', 'network_size']
        
        power_relationships = []
        
        # Calculate power scores for each entity
        entity_power_scores = {}
        for entity_id, entity_data in self.entities_data.items():
            power_score = 0
            for attr in power_attributes:
                value = entity_data['attributes'].get(attr, 0)
                if isinstance(value, (int, float)):
                    power_score += value
                elif isinstance(value, str):
                    # Simple heuristic for string values
                    power_score += len(value.split())
            
            entity_power_scores[entity_id] = power_score
        
        # Create power-based relationships
        sorted_entities = sorted(entity_power_scores.items(), key=lambda x: x[1], reverse=True)
        
        # Top 20% influence others
        influential_count = max(1, len(sorted_entities) // 5)
        influential_entities = [entity_id for entity_id, _ in sorted_entities[:influential_count]]
        
        for influencer in influential_entities:
            influencer_power = entity_power_scores[influencer]
            
            for entity_id, power_score in entity_power_scores.items():
                if entity_id != influencer and power_score < influencer_power * 0.7:
                    # Create power dependency
                    weight = min(0.9, (influencer_power - power_score) / influencer_power)
                    relationship = {
                        'source': influencer,
                        'target': entity_id,
                        'weight': weight,
                        'type': 'power'
                    }
                    power_relationships.append(relationship)
        
        return power_relationships
    
    def build_independence_model(self, auto_detect_dependencies: bool = True) -> IndependenceModel:
        """
        Build an Independence Model from the loaded data
        
        Args:
            auto_detect_dependencies: Whether to automatically detect dependencies
            
        Returns:
            IndependenceModel: Configured model ready for analysis
        """
        self.model = IndependenceModel()
        
        # Add entities to model
        for entity_id, entity_data in self.entities_data.items():
            entity = Entity(
                id=entity_id,
                name=entity_data['name'],
                attributes=entity_data['attributes']
            )
            self.model.add_entity(entity)
        
        # Add explicit relationships
        for relationship in self.relationships_data:
            self.model.add_dependency(
                source_id=relationship['source'],
                target_id=relationship['target'],
                weight=relationship['weight']
            )
        
        # Auto-detect additional dependencies if requested
        if auto_detect_dependencies:
            # Detect family dependencies
            family_deps = self.detect_family_dependencies()
            for dep in family_deps:
                self.model.add_dependency(dep['source'], dep['target'], dep['weight'])
            
            # Detect institutional dependencies
            institutional_deps = self.detect_institutional_dependencies()
            for dep in institutional_deps:
                self.model.add_dependency(dep['source'], dep['target'], dep['weight'])
            
            # Detect power dependencies
            power_deps = self.detect_power_dependencies()
            for dep in power_deps:
                self.model.add_dependency(dep['source'], dep['target'], dep['weight'])
        
        return self.model
    
    def export_processed_data(self, output_file: str) -> bool:
        """
        Export processed data to JSON format
        
        Args:
            output_file: Path to output JSON file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            data = {
                'entities': self.entities_data,
                'relationships': self.relationships_data,
                'statistics': {
                    'total_entities': len(self.entities_data),
                    'total_relationships': len(self.relationships_data),
                    'relationship_types': {}
                }
            }
            
            # Count relationship types
            for rel in self.relationships_data:
                rel_type = rel.get('type', 'unknown')
                data['statistics']['relationship_types'][rel_type] = \
                    data['statistics']['relationship_types'].get(rel_type, 0) + 1
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
            
        except Exception as e:
            print(f"Error exporting processed data: {e}")
            return False


class PhilippinePoliticalDataProcessor(DataProcessor):
    """
    Specialized processor for Philippine political network data
    """
    
    def __init__(self):
        super().__init__()
        self.political_families = []
        self.dynasty_threshold = 2  # Minimum family members for dynasty classification
    
    def detect_political_dynasties(self) -> Dict[str, List[str]]:
        """
        Detect political dynasties in the data
        
        Returns:
            Dict mapping family names to list of member IDs
        """
        dynasties = {}
        
        # Group by family name
        families = {}
        for entity_id, entity_data in self.entities_data.items():
            surname = entity_data['attributes'].get('surname', '').strip()
            if surname:
                if surname not in families:
                    families[surname] = []
                families[surname].append(entity_id)
        
        # Identify dynasties (families with multiple political members)
        for family_name, members in families.items():
            if len(members) >= self.dynasty_threshold:
                # Verify they're in political positions
                political_members = []
                for member_id in members:
                    member_data = self.entities_data[member_id]
                    position = member_data['attributes'].get('position', '').lower()
                    
                    # Check if position indicates political role
                    political_keywords = ['mayor', 'governor', 'congressman', 'senator', 
                                        'barangay', 'councilor', 'vice']
                    if any(keyword in position for keyword in political_keywords):
                        political_members.append(member_id)
                
                if len(political_members) >= self.dynasty_threshold:
                    dynasties[family_name] = political_members
        
        return dynasties
    
    def analyze_corruption_indicators(self, corruption_attributes: List[str] = None) -> Dict[str, float]:
        """
        Analyze corruption risk indicators for entities
        
        Args:
            corruption_attributes: List of attributes that may indicate corruption risk
            
        Returns:
            Dict mapping entity IDs to corruption risk scores (0-1)
        """
        if corruption_attributes is None:
            corruption_attributes = [
                'unexplained_wealth', 'business_interests', 'years_in_office',
                'family_businesses', 'contract_awards', 'asset_growth'
            ]
        
        corruption_scores = {}
        
        for entity_id, entity_data in self.entities_data.items():
            risk_score = 0
            max_possible_score = 0
            
            for attr in corruption_attributes:
                value = entity_data['attributes'].get(attr, 0)
                
                if attr == 'years_in_office':
                    # Longer tenure may indicate entrenched power
                    normalized_value = min(1.0, value / 20)  # Normalize to 20 years max
                    risk_score += normalized_value * 0.3
                    max_possible_score += 0.3
                
                elif attr in ['unexplained_wealth', 'asset_growth']:
                    # High unexplained wealth is a red flag
                    if isinstance(value, (int, float)) and value > 0:
                        # Assume values are already in millions or normalized
                        normalized_value = min(1.0, value / 100)
                        risk_score += normalized_value * 0.4
                    max_possible_score += 0.4
                
                elif attr in ['business_interests', 'family_businesses']:
                    # Multiple business interests while in office
                    if isinstance(value, (int, float)):
                        normalized_value = min(1.0, value / 10)
                        risk_score += normalized_value * 0.2
                    max_possible_score += 0.2
                
                elif attr == 'contract_awards':
                    # Contracts awarded to family/friends
                    if isinstance(value, (int, float)) and value > 0:
                        normalized_value = min(1.0, value / 50)
                        risk_score += normalized_value * 0.1
                    max_possible_score += 0.1
            
            # Normalize final score
            if max_possible_score > 0:
                corruption_scores[entity_id] = risk_score / max_possible_score
            else:
                corruption_scores[entity_id] = 0.0
        
        return corruption_scores