"""
Independence-Driven Data Modeling: Core Framework

This module implements the Markov-based approach to reducing hidden dependencies
in data systems, particularly for analyzing dynastic and corruption-prone systems.
"""

import numpy as np
import pandas as pd
import networkx as nx
from typing import Dict, List, Tuple, Optional, Any
from scipy import stats
from sklearn.preprocessing import StandardScaler
from dataclasses import dataclass


@dataclass
class Entity:
    """Represents an entity in the independence model"""
    id: str
    name: str
    attributes: Dict[str, Any]
    dependencies: List[str] = None
    independence_score: float = 0.0
    
    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = []


class IndependenceModel:
    """
    Core class implementing the Independence-Driven Data Modeling framework
    using Markov-based probabilistic reasoning.
    """
    
    def __init__(self, alpha: float = 0.85, max_iterations: int = 100, tolerance: float = 1e-6):
        """
        Initialize the Independence Model
        
        Args:
            alpha: Damping factor for Markov chain convergence (default: 0.85)
            max_iterations: Maximum iterations for convergence (default: 100)
            tolerance: Convergence tolerance (default: 1e-6)
        """
        self.alpha = alpha
        self.max_iterations = max_iterations
        self.tolerance = tolerance
        self.entities = {}
        self.dependency_matrix = None
        self.independence_scores = None
        self.transition_matrix = None
        self.network = nx.DiGraph()
        
    def add_entity(self, entity: Entity) -> None:
        """Add an entity to the model"""
        self.entities[entity.id] = entity
        self.network.add_node(entity.id, **entity.attributes)
        
    def add_dependency(self, source_id: str, target_id: str, weight: float = 1.0) -> None:
        """
        Add a dependency relationship between two entities
        
        Args:
            source_id: ID of the source entity (influencer)
            target_id: ID of the target entity (influenced)
            weight: Strength of the dependency (default: 1.0)
        """
        if source_id in self.entities and target_id in self.entities:
            self.entities[target_id].dependencies.append(source_id)
            self.network.add_edge(source_id, target_id, weight=weight)
        
    def build_dependency_matrix(self) -> np.ndarray:
        """
        Build the dependency matrix from entity relationships
        
        Returns:
            numpy.ndarray: Dependency matrix where element [i,j] represents
                          the influence of entity i on entity j
        """
        entity_ids = list(self.entities.keys())
        n = len(entity_ids)
        matrix = np.zeros((n, n))
        
        for i, source_id in enumerate(entity_ids):
            for j, target_id in enumerate(entity_ids):
                if self.network.has_edge(source_id, target_id):
                    weight = self.network[source_id][target_id]['weight']
                    matrix[i][j] = weight
                    
        self.dependency_matrix = matrix
        return matrix
    
    def calculate_transition_matrix(self) -> np.ndarray:
        """
        Calculate the Markov transition matrix for independence modeling
        
        Returns:
            numpy.ndarray: Transition matrix for the Markov chain
        """
        if self.dependency_matrix is None:
            self.build_dependency_matrix()
            
        # Normalize rows to create transition probabilities
        row_sums = self.dependency_matrix.sum(axis=1)
        # Handle entities with no outgoing dependencies
        row_sums[row_sums == 0] = 1
        
        self.transition_matrix = self.dependency_matrix / row_sums[:, np.newaxis]
        return self.transition_matrix
    
    def compute_independence_scores(self) -> Dict[str, float]:
        """
        Compute independence scores using Markov chain convergence
        
        The independence score represents how much an entity's state
        depends on its own attributes versus inherited influences.
        
        Returns:
            Dict[str, float]: Independence scores for each entity
        """
        if self.transition_matrix is None:
            self.calculate_transition_matrix()
            
        n = len(self.entities)
        entity_ids = list(self.entities.keys())
        
        # Initialize with uniform distribution
        current_state = np.ones(n) / n
        
        # Iteratively compute steady state
        for iteration in range(self.max_iterations):
            # Apply Markov transition with damping factor
            next_state = (1 - self.alpha) * (np.ones(n) / n) + \
                        self.alpha * np.dot(self.transition_matrix.T, current_state)
            
            # Check for convergence
            if np.linalg.norm(next_state - current_state) < self.tolerance:
                break
                
            current_state = next_state
        
        # Convert to independence scores (inverse of dependency influence)
        independence_scores = 1.0 / (1.0 + current_state)
        
        # Normalize to 0-1 range
        min_score, max_score = independence_scores.min(), independence_scores.max()
        if max_score > min_score:
            independence_scores = (independence_scores - min_score) / (max_score - min_score)
        
        # Store scores in entities and return as dictionary
        result = {}
        for i, entity_id in enumerate(entity_ids):
            score = float(independence_scores[i])
            self.entities[entity_id].independence_score = score
            result[entity_id] = score
            
        self.independence_scores = result
        return result
    
    def detect_influential_nodes(self, threshold: float = 0.8) -> List[str]:
        """
        Detect nodes with disproportionate influence (low independence scores)
        
        Args:
            threshold: Independence score threshold below which nodes are considered influential
            
        Returns:
            List[str]: Entity IDs of highly influential nodes
        """
        if self.independence_scores is None:
            self.compute_independence_scores()
            
        influential_nodes = [
            entity_id for entity_id, score in self.independence_scores.items()
            if score < (1 - threshold)  # Low independence = high influence
        ]
        
        return influential_nodes
    
    def simulate_fair_outcomes(self, attribute: str, remove_influential: bool = True) -> Dict[str, float]:
        """
        Simulate outcomes if dependencies were reduced or removed
        
        Args:
            attribute: The attribute to simulate fair outcomes for
            remove_influential: Whether to remove influential nodes from calculations
            
        Returns:
            Dict[str, float]: Simulated fair values for each entity
        """
        if self.independence_scores is None:
            self.compute_independence_scores()
            
        entity_ids = list(self.entities.keys())
        fair_outcomes = {}
        
        # Get original attribute values
        original_values = [
            self.entities[entity_id].attributes.get(attribute, 0)
            for entity_id in entity_ids
        ]
        
        if remove_influential:
            # Identify influential nodes to isolate
            influential_nodes = self.detect_influential_nodes()
            
            # Calculate fair outcomes by weighting with independence scores
            for entity_id in entity_ids:
                if entity_id not in influential_nodes:
                    # Base value weighted by independence score
                    base_value = self.entities[entity_id].attributes.get(attribute, 0)
                    independence_weight = self.independence_scores[entity_id]
                    
                    # Apply independence weighting
                    fair_value = base_value * independence_weight + \
                               np.mean(original_values) * (1 - independence_weight)
                    
                    fair_outcomes[entity_id] = fair_value
                else:
                    # Influential nodes get median value (neutralized influence)
                    fair_outcomes[entity_id] = np.median(original_values)
        else:
            # Simple independence weighting without removing influential nodes
            for entity_id in entity_ids:
                base_value = self.entities[entity_id].attributes.get(attribute, 0)
                independence_weight = self.independence_scores[entity_id]
                
                fair_value = base_value * independence_weight + \
                           np.mean(original_values) * (1 - independence_weight)
                
                fair_outcomes[entity_id] = fair_value
        
        return fair_outcomes
    
    def analyze_bias_reduction(self, attribute: str) -> Dict[str, Any]:
        """
        Analyze the impact of bias reduction on a specific attribute
        
        Args:
            attribute: The attribute to analyze
            
        Returns:
            Dict containing analysis results
        """
        original_outcomes = {
            entity_id: entity.attributes.get(attribute, 0)
            for entity_id, entity in self.entities.items()
        }
        
        fair_outcomes = self.simulate_fair_outcomes(attribute)
        
        # Calculate statistics
        original_values = list(original_outcomes.values())
        fair_values = list(fair_outcomes.values())
        
        analysis = {
            'original_mean': np.mean(original_values),
            'fair_mean': np.mean(fair_values),
            'original_std': np.std(original_values),
            'fair_std': np.std(fair_values),
            'bias_reduction': np.std(original_values) - np.std(fair_values),
            'correlation': stats.pearsonr(original_values, fair_values)[0],
            'influential_nodes': self.detect_influential_nodes(),
            'original_outcomes': original_outcomes,
            'fair_outcomes': fair_outcomes
        }
        
        return analysis
    
    def export_network_data(self) -> Dict[str, Any]:
        """
        Export network data for visualization
        
        Returns:
            Dict containing nodes and edges data
        """
        nodes = []
        for entity_id, entity in self.entities.items():
            node_data = {
                'id': entity_id,
                'name': entity.name,
                'independence_score': entity.independence_score,
                'attributes': entity.attributes
            }
            nodes.append(node_data)
        
        edges = []
        for source, target, data in self.network.edges(data=True):
            edge_data = {
                'source': source,
                'target': target,
                'weight': data.get('weight', 1.0)
            }
            edges.append(edge_data)
        
        return {
            'nodes': nodes,
            'edges': edges,
            'dependency_matrix': self.dependency_matrix.tolist() if self.dependency_matrix is not None else None,
            'independence_scores': self.independence_scores
        }