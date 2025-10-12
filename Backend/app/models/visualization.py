"""
Visualization components for Independence-Driven Data Modeling

This module creates network graphs, dependency charts, and analysis visualizations
using matplotlib and plotly for interactive web display.
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import networkx as nx
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Any, Optional
import json
import base64
from io import BytesIO


class NetworkVisualizer:
    """Creates network visualizations for entity relationships and dependencies"""
    
    def __init__(self, figsize: Tuple[int, int] = (12, 8)):
        self.figsize = figsize
        self.color_schemes = {
            'independence': ['#ff4444', '#ffaa44', '#44ff44'],  # Red to Green
            'influence': ['#4444ff', '#aa44ff', '#ff4444'],    # Blue to Red
            'corruption': ['#44ff44', '#ffff44', '#ff4444']    # Green to Red
        }
    
    def create_network_graph_matplotlib(self, network_data: Dict, 
                                      color_by: str = 'independence_score',
                                      save_path: Optional[str] = None) -> str:
        """
        Create network graph using matplotlib
        
        Args:
            network_data: Network data from IndependenceModel.export_network_data()
            color_by: Attribute to color nodes by
            save_path: Optional path to save the figure
            
        Returns:
            Base64 encoded image string for web display
        """
        # Create NetworkX graph
        G = nx.DiGraph()
        
        # Add nodes
        node_colors = []
        node_sizes = []
        labels = {}
        
        for node in network_data['nodes']:
            G.add_node(node['id'])
            labels[node['id']] = node['name']
            
            # Determine node color based on attribute
            if color_by == 'independence_score':
                color_value = node.get('independence_score', 0.5)
                node_colors.append(color_value)
            else:
                # Use attribute value or default
                attr_value = node['attributes'].get(color_by, 0)
                node_colors.append(attr_value)
            
            # Node size based on importance (connections or scores)
            size = 300 + (node.get('independence_score', 0.5) * 700)
            node_sizes.append(size)
        
        # Add edges
        edge_weights = []
        for edge in network_data['edges']:
            G.add_edge(edge['source'], edge['target'])
            edge_weights.append(edge['weight'])
        
        # Create layout
        try:
            pos = nx.spring_layout(G, k=2, iterations=50)
        except:
            pos = nx.random_layout(G)
        
        # Create matplotlib figure
        plt.figure(figsize=self.figsize)
        plt.clf()
        
        # Draw network
        nx.draw_networkx_nodes(G, pos, 
                              node_color=node_colors, 
                              node_size=node_sizes,
                              cmap=plt.cm.RdYlGn_r if color_by == 'independence_score' else plt.cm.viridis,
                              alpha=0.8)
        
        nx.draw_networkx_edges(G, pos, 
                              width=[w*3 for w in edge_weights],
                              alpha=0.6, 
                              edge_color='gray',
                              arrows=True,
                              arrowsize=20)
        
        nx.draw_networkx_labels(G, pos, labels, font_size=8, font_weight='bold')
        
        plt.title(f'Entity Network - Colored by {color_by.replace("_", " ").title()}')
        plt.axis('off')
        
        # Save or convert to base64
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        # Convert to base64 for web display
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        buffer.close()
        plt.close()
        
        return image_base64
    
    def create_interactive_network_plotly(self, network_data: Dict, 
                                        color_by: str = 'independence_score') -> str:
        """
        Create interactive network graph using Plotly
        
        Args:
            network_data: Network data from IndependenceModel.export_network_data()
            color_by: Attribute to color nodes by
            
        Returns:
            HTML string for embedding in web page
        """
        # Create NetworkX graph for layout
        G = nx.DiGraph()
        
        node_info = {}
        for node in network_data['nodes']:
            G.add_node(node['id'])
            node_info[node['id']] = node
        
        for edge in network_data['edges']:
            G.add_edge(edge['source'], edge['target'], weight=edge['weight'])
        
        # Generate layout
        try:
            pos = nx.spring_layout(G, k=2, iterations=50)
        except:
            pos = nx.random_layout(G)
        
        # Prepare node traces
        node_x = []
        node_y = []
        node_text = []
        node_color = []
        node_size = []
        
        for node_id in G.nodes():
            x, y = pos[node_id]
            node_x.append(x)
            node_y.append(y)
            
            node_data = node_info[node_id]
            
            # Create hover text
            hover_text = f"<b>{node_data['name']}</b><br>"
            hover_text += f"ID: {node_id}<br>"
            hover_text += f"Independence Score: {node_data.get('independence_score', 'N/A'):.3f}<br>"
            
            for attr, value in node_data['attributes'].items():
                hover_text += f"{attr}: {value}<br>"
            
            node_text.append(hover_text)
            
            # Color and size
            if color_by == 'independence_score':
                color_val = node_data.get('independence_score', 0.5)
            else:
                color_val = node_data['attributes'].get(color_by, 0)
            
            node_color.append(color_val)
            node_size.append(15 + (node_data.get('independence_score', 0.5) * 25))
        
        # Prepare edge traces
        edge_x = []
        edge_y = []
        edge_info = []
        
        for edge in network_data['edges']:
            x0, y0 = pos[edge['source']]
            x1, y1 = pos[edge['target']]
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
            
            edge_info.append(f"From: {edge['source']} To: {edge['target']}<br>Weight: {edge['weight']:.3f}")
        
        # Create Plotly figure
        fig = go.Figure()
        
        # Add edges
        fig.add_trace(go.Scatter(
            x=edge_x, y=edge_y,
            line=dict(width=2, color='lightgray'),
            hoverinfo='none',
            mode='lines',
            name='Dependencies'
        ))
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            hoverinfo='text',
            hovertext=node_text,
            text=[node_info[node_id]['name'] for node_id in G.nodes()],
            textposition="middle center",
            textfont=dict(size=8, color='black'),
            marker=dict(
                size=node_size,
                color=node_color,
                colorscale='RdYlGn' if color_by == 'independence_score' else 'Viridis',
                showscale=True,
                colorbar=dict(
                    title=color_by.replace('_', ' ').title(),
                    titleside='right',
                    tickmode='linear'
                ),
                line=dict(width=2, color='black')
            ),
            name='Entities'
        ))
        
        fig.update_layout(
            title=f'Interactive Entity Network - {color_by.replace("_", " ").title()}',
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20,l=5,r=5,t=40),
            annotations=[ dict(
                text="Hover over nodes for details. Drag to pan, scroll to zoom.",
                showarrow=False,
                xref="paper", yref="paper",
                x=0.005, y=-0.002,
                xanchor='left', yanchor='bottom',
                font=dict(color='gray', size=10)
            )],
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
        )
        
        return fig.to_html(include_plotlyjs=True, div_id="network-graph")
    
    def create_independence_distribution_chart(self, independence_scores: Dict[str, float],
                                             entity_names: Dict[str, str] = None) -> str:
        """
        Create distribution chart of independence scores
        
        Args:
            independence_scores: Dict mapping entity IDs to independence scores
            entity_names: Optional dict mapping entity IDs to names
            
        Returns:
            HTML string for Plotly chart
        """
        if not entity_names:
            entity_names = {eid: f"Entity {eid}" for eid in independence_scores.keys()}
        
        # Prepare data
        entities = list(independence_scores.keys())
        scores = list(independence_scores.values())
        names = [entity_names.get(eid, f"Entity {eid}") for eid in entities]
        
        # Create bar chart
        fig = go.Figure(data=[
            go.Bar(
                x=names,
                y=scores,
                marker_color=scores,
                marker_colorscale='RdYlGn',
                text=[f'{score:.3f}' for score in scores],
                textposition='auto',
                hovertemplate='<b>%{x}</b><br>Independence Score: %{y:.3f}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title='Independence Scores Distribution',
            xaxis_title='Entities',
            yaxis_title='Independence Score',
            yaxis=dict(range=[0, 1]),
            showlegend=False
        )
        
        return fig.to_html(include_plotlyjs=True, div_id="independence-distribution")
    
    def create_bias_comparison_chart(self, bias_analysis: Dict[str, Any]) -> str:
        """
        Create comparison chart showing original vs fair outcomes
        
        Args:
            bias_analysis: Results from IndependenceModel.analyze_bias_reduction()
            
        Returns:
            HTML string for Plotly chart
        """
        original_outcomes = bias_analysis['original_outcomes']
        fair_outcomes = bias_analysis['fair_outcomes']
        
        entities = list(original_outcomes.keys())
        original_values = [original_outcomes[eid] for eid in entities]
        fair_values = [fair_outcomes[eid] for eid in entities]
        
        # Create comparison chart
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=entities,
            y=original_values,
            name='Original Outcomes',
            marker_color='lightcoral',
            opacity=0.7
        ))
        
        fig.add_trace(go.Bar(
            x=entities,
            y=fair_values,
            name='Fair Outcomes (Independence-Driven)',
            marker_color='lightgreen',
            opacity=0.7
        ))
        
        fig.update_layout(
            title='Original vs Fair Outcomes Comparison',
            xaxis_title='Entities',
            yaxis_title='Outcome Value',
            barmode='group',
            hovermode='x unified'
        )
        
        return fig.to_html(include_plotlyjs=True, div_id="bias-comparison")
    
    def create_dependency_matrix_heatmap(self, dependency_matrix: List[List[float]], 
                                       entity_labels: List[str]) -> str:
        """
        Create heatmap of dependency matrix
        
        Args:
            dependency_matrix: 2D list representing dependency relationships
            entity_labels: List of entity names for axis labels
            
        Returns:
            HTML string for Plotly heatmap
        """
        fig = go.Figure(data=go.Heatmap(
            z=dependency_matrix,
            x=entity_labels,
            y=entity_labels,
            colorscale='Blues',
            hovertemplate='From: %{y}<br>To: %{x}<br>Dependency: %{z:.3f}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Dependency Matrix Heatmap',
            xaxis_title='Target Entities',
            yaxis_title='Source Entities'
        )
        
        return fig.to_html(include_plotlyjs=True, div_id="dependency-heatmap")
    
    def create_corruption_risk_chart(self, corruption_scores: Dict[str, float],
                                   entity_names: Dict[str, str] = None) -> str:
        """
        Create visualization for corruption risk analysis
        
        Args:
            corruption_scores: Dict mapping entity IDs to corruption risk scores
            entity_names: Optional dict mapping entity IDs to names
            
        Returns:
            HTML string for Plotly chart
        """
        if not entity_names:
            entity_names = {eid: f"Entity {eid}" for eid in corruption_scores.keys()}
        
        # Prepare data
        entities = list(corruption_scores.keys())
        scores = list(corruption_scores.values())
        names = [entity_names.get(eid, f"Entity {eid}") for eid in entities]
        
        # Categorize risk levels
        risk_colors = []
        risk_labels = []
        for score in scores:
            if score >= 0.7:
                risk_colors.append('red')
                risk_labels.append('High Risk')
            elif score >= 0.4:
                risk_colors.append('orange')
                risk_labels.append('Medium Risk')
            else:
                risk_colors.append('green')
                risk_labels.append('Low Risk')
        
        # Create scatter plot
        fig = go.Figure(data=go.Scatter(
            x=names,
            y=scores,
            mode='markers',
            marker=dict(
                color=risk_colors,
                size=[15 + score*20 for score in scores],
                opacity=0.7,
                line=dict(width=2, color='black')
            ),
            text=risk_labels,
            hovertemplate='<b>%{x}</b><br>Risk Score: %{y:.3f}<br>Risk Level: %{text}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Corruption Risk Assessment',
            xaxis_title='Entities',
            yaxis_title='Corruption Risk Score',
            yaxis=dict(range=[0, 1]),
            showlegend=False
        )
        
        return fig.to_html(include_plotlyjs=True, div_id="corruption-risk")
    
    def create_dynasty_network(self, dynasties: Dict[str, List[str]], 
                             entity_names: Dict[str, str] = None) -> str:
        """
        Create network visualization highlighting political dynasties
        
        Args:
            dynasties: Dict mapping family names to list of member entity IDs
            entity_names: Optional dict mapping entity IDs to names
            
        Returns:
            HTML string for Plotly network graph
        """
        if not entity_names:
            entity_names = {eid: f"Entity {eid}" for dynasty_members in dynasties.values() 
                           for eid in dynasty_members}
        
        # Create graph
        G = nx.Graph()
        
        # Color palette for families
        colors = px.colors.qualitative.Set3
        family_colors = {}
        
        node_x = []
        node_y = []
        node_text = []
        node_color = []
        node_size = []
        
        # Process each dynasty
        for i, (family_name, members) in enumerate(dynasties.items()):
            family_color = colors[i % len(colors)]
            family_colors[family_name] = family_color
            
            # Add nodes for family members
            for member_id in members:
                G.add_node(member_id, family=family_name)
            
            # Connect family members
            for j, member1 in enumerate(members):
                for member2 in members[j+1:]:
                    G.add_edge(member1, member2, family=family_name)
        
        # Generate layout
        try:
            pos = nx.spring_layout(G, k=3, iterations=50)
        except:
            pos = nx.random_layout(G)
        
        # Prepare node data
        for node_id in G.nodes():
            x, y = pos[node_id]
            node_x.append(x)
            node_y.append(y)
            
            family = G.nodes[node_id]['family']
            node_color.append(family_colors[family])
            node_size.append(20)
            
            hover_text = f"<b>{entity_names.get(node_id, node_id)}</b><br>"
            hover_text += f"Family: {family}<br>"
            hover_text += f"ID: {node_id}"
            node_text.append(hover_text)
        
        # Prepare edge data
        edge_x = []
        edge_y = []
        
        for edge in G.edges():
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
        
        # Create figure
        fig = go.Figure()
        
        # Add edges
        fig.add_trace(go.Scatter(
            x=edge_x, y=edge_y,
            line=dict(width=3, color='gray'),
            hoverinfo='none',
            mode='lines',
            name='Family Connections'
        ))
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            hoverinfo='text',
            hovertext=node_text,
            text=[entity_names.get(node_id, node_id) for node_id in G.nodes()],
            textposition="middle center",
            marker=dict(
                size=node_size,
                color=node_color,
                line=dict(width=2, color='black')
            ),
            name='Dynasty Members'
        ))
        
        fig.update_layout(
            title='Political Dynasty Network',
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20,l=5,r=5,t=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
        )
        
        return fig.to_html(include_plotlyjs=True, div_id="dynasty-network")