"""
Statistical Independence Testing for Political Networks

This module tests whether politician connections and funding amounts are independent
or correlated, using various statistical tests and network analysis methods.
"""

import numpy as np
import pandas as pd
import json
from typing import Dict, List, Tuple, Any, Optional
from scipy import stats
from scipy.stats import chi2_contingency, spearmanr, pearsonr, mannwhitneyu, kruskal
import networkx as nx
from dataclasses import dataclass
import warnings
warnings.filterwarnings('ignore')


@dataclass
class Politician:
    """Represents a politician with their connections and funding"""
    id: str
    name: str
    connections: List[str]  # List of connected politician IDs
    funding_amount: float
    position: str = ""
    party: str = ""
    district: str = ""
    years_in_office: int = 0
    
    @property
    def connection_count(self) -> int:
        """Number of connections this politician has"""
        return len(self.connections)


class PoliticalIndependenceAnalyzer:
    """
    Main class for analyzing independence between political connections and funding
    """
    
    def __init__(self):
        self.politicians = {}
        self.network = nx.Graph()
        self.connection_counts = []
        self.funding_amounts = []
        self.results = {}
        
    def load_political_data(self, json_file_path: str) -> bool:
        """
        Load political data from JSON file
        
        Expected JSON format:
        {
            "politicians": [
                {
                    "id": "POL001",
                    "name": "Juan Dela Cruz",
                    "connections": ["POL002", "POL003"],
                    "funding_amount": 5000000,
                    "position": "Mayor",
                    "party": "Liberal",
                    "district": "District 1",
                    "years_in_office": 6
                },
                ...
            ]
        }
        
        Args:
            json_file_path: Path to JSON file containing political data
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(json_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.politicians = {}
            self.network = nx.Graph()
            
            # Load politicians
            for pol_data in data.get('politicians', []):
                politician = Politician(
                    id=pol_data['id'],
                    name=pol_data['name'],
                    connections=pol_data.get('connections', []),
                    funding_amount=float(pol_data['funding_amount']),
                    position=pol_data.get('position', ''),
                    party=pol_data.get('party', ''),
                    district=pol_data.get('district', ''),
                    years_in_office=int(pol_data.get('years_in_office', 0))
                )
                
                self.politicians[politician.id] = politician
                self.network.add_node(politician.id, 
                                    name=politician.name,
                                    funding=politician.funding_amount,
                                    connections=politician.connection_count)
            
            # Add edges to network
            for politician in self.politicians.values():
                for connection_id in politician.connections:
                    if connection_id in self.politicians:
                        self.network.add_edge(politician.id, connection_id)
            
            # Prepare data arrays for analysis
            self.connection_counts = [pol.connection_count for pol in self.politicians.values()]
            self.funding_amounts = [pol.funding_amount for pol in self.politicians.values()]
            
            print(f"Loaded {len(self.politicians)} politicians with {self.network.number_of_edges()} connections")
            return True
            
        except Exception as e:
            print(f"Error loading political data: {e}")
            return False
    
    def perform_correlation_analysis(self) -> Dict[str, Any]:
        """
        Test correlation between connection counts and funding amounts
        
        Returns:
            Dictionary containing correlation analysis results
        """
        results = {}
        
        if len(self.connection_counts) < 3:
            return {"error": "Insufficient data for correlation analysis"}
        
        # Pearson correlation (linear relationship)
        pearson_corr, pearson_p = pearsonr(self.connection_counts, self.funding_amounts)
        
        # Spearman correlation (monotonic relationship)
        spearman_corr, spearman_p = spearmanr(self.connection_counts, self.funding_amounts)
        
        results['pearson'] = {
            'correlation': float(pearson_corr),
            'p_value': float(pearson_p),
            'significant': pearson_p < 0.05,
            'interpretation': self._interpret_correlation(pearson_corr, pearson_p)
        }
        
        results['spearman'] = {
            'correlation': float(spearman_corr),
            'p_value': float(spearman_p),
            'significant': spearman_p < 0.05,
            'interpretation': self._interpret_correlation(spearman_corr, spearman_p)
        }
        
        return results
    
    def perform_independence_test(self, connection_bins: int = 3, funding_bins: int = 3) -> Dict[str, Any]:
        """
        Test independence using chi-square test of independence
        
        Args:
            connection_bins: Number of bins for connection counts
            funding_bins: Number of bins for funding amounts
            
        Returns:
            Dictionary containing independence test results
        """
        if len(self.connection_counts) < 5:
            return {"error": "Insufficient data for independence test"}
        
        # Create bins for connection counts
        connection_binned = pd.cut(self.connection_counts, bins=connection_bins, 
                                 labels=[f'Low ({connection_bins})', f'Medium ({connection_bins})', f'High ({connection_bins})'][:connection_bins])
        
        # Create bins for funding amounts
        funding_binned = pd.cut(self.funding_amounts, bins=funding_bins,
                              labels=[f'Low ({funding_bins})', f'Medium ({funding_bins})', f'High ({funding_bins})'][:funding_bins])
        
        # Create contingency table
        contingency_table = pd.crosstab(connection_binned, funding_binned)
        
        # Perform chi-square test
        chi2_stat, p_value, dof, expected = chi2_contingency(contingency_table)
        
        # Calculate Cramér's V (effect size)
        n = np.sum(contingency_table.values)
        cramers_v = np.sqrt(chi2_stat / (n * (min(contingency_table.shape) - 1)))
        
        results = {
            'chi2_statistic': float(chi2_stat),
            'p_value': float(p_value),
            'degrees_of_freedom': int(dof),
            'cramers_v': float(cramers_v),
            'significant': p_value < 0.05,
            'contingency_table': contingency_table.to_dict(),
            'expected_frequencies': expected.tolist(),
            'interpretation': self._interpret_independence_test(p_value, cramers_v)
        }
        
        return results
    
    def perform_group_comparison_test(self) -> Dict[str, Any]:
        """
        Compare funding amounts across different connection level groups
        
        Returns:
            Dictionary containing group comparison test results
        """
        if len(self.connection_counts) < 5:
            return {"error": "Insufficient data for group comparison"}
        
        # Divide politicians into connection groups
        connection_terciles = np.percentile(self.connection_counts, [33, 67])
        
        low_conn_funding = []
        med_conn_funding = []
        high_conn_funding = []
        
        for i, conn_count in enumerate(self.connection_counts):
            funding = self.funding_amounts[i]
            
            if conn_count <= connection_terciles[0]:
                low_conn_funding.append(funding)
            elif conn_count <= connection_terciles[1]:
                med_conn_funding.append(funding)
            else:
                high_conn_funding.append(funding)
        
        # Perform Kruskal-Wallis test (non-parametric ANOVA)
        groups = [low_conn_funding, med_conn_funding, high_conn_funding]
        groups = [g for g in groups if len(g) > 0]  # Remove empty groups
        
        if len(groups) < 2:
            return {"error": "Insufficient groups for comparison"}
        
        kruskal_stat, kruskal_p = kruskal(*groups)
        
        # Perform pairwise Mann-Whitney U tests
        pairwise_results = {}
        group_names = ['Low', 'Medium', 'High'][:len(groups)]
        
        for i in range(len(groups)):
            for j in range(i+1, len(groups)):
                if len(groups[i]) > 0 and len(groups[j]) > 0:
                    u_stat, u_p = mannwhitneyu(groups[i], groups[j], alternative='two-sided')
                    pairwise_results[f'{group_names[i]} vs {group_names[j]}'] = {
                        'u_statistic': float(u_stat),
                        'p_value': float(u_p),
                        'significant': u_p < 0.05
                    }
        
        # Calculate group statistics
        group_stats = {}
        for i, group in enumerate(groups):
            group_stats[group_names[i]] = {
                'count': len(group),
                'mean': float(np.mean(group)),
                'median': float(np.median(group)),
                'std': float(np.std(group))
            }
        
        results = {
            'kruskal_wallis': {
                'statistic': float(kruskal_stat),
                'p_value': float(kruskal_p),
                'significant': kruskal_p < 0.05
            },
            'pairwise_comparisons': pairwise_results,
            'group_statistics': group_stats,
            'interpretation': self._interpret_group_comparison(kruskal_p, group_stats)
        }
        
        return results
    
    def perform_network_analysis(self) -> Dict[str, Any]:
        """
        Analyze network properties and their relationship to funding
        
        Returns:
            Dictionary containing network analysis results
        """
        if self.network.number_of_nodes() == 0:
            return {"error": "No network data available"}
        
        # Calculate network metrics
        centrality_measures = {
            'degree': nx.degree_centrality(self.network),
            'betweenness': nx.betweenness_centrality(self.network),
            'closeness': nx.closeness_centrality(self.network),
            'eigenvector': nx.eigenvector_centrality(self.network, max_iter=1000)
        }
        
        # Test correlation between centrality measures and funding
        centrality_correlations = {}
        
        for measure_name, centrality_dict in centrality_measures.items():
            centrality_values = [centrality_dict[pol_id] for pol_id in self.politicians.keys()]
            funding_values = [self.politicians[pol_id].funding_amount for pol_id in self.politicians.keys()]
            
            if len(centrality_values) > 2:
                corr, p_val = spearmanr(centrality_values, funding_values)
                centrality_correlations[measure_name] = {
                    'correlation': float(corr),
                    'p_value': float(p_val),
                    'significant': p_val < 0.05
                }
        
        # Network-level statistics
        network_stats = {
            'nodes': self.network.number_of_nodes(),
            'edges': self.network.number_of_edges(),
            'density': nx.density(self.network),
            'average_clustering': nx.average_clustering(self.network),
            'connected_components': nx.number_connected_components(self.network)
        }
        
        results = {
            'network_statistics': network_stats,
            'centrality_funding_correlations': centrality_correlations,
            'interpretation': self._interpret_network_analysis(centrality_correlations, network_stats)
        }
        
        return results
    
    def run_complete_analysis(self) -> Dict[str, Any]:
        """
        Run all independence tests and analyses
        
        Returns:
            Dictionary containing all analysis results
        """
        if not self.politicians:
            return {"error": "No data loaded. Please load political data first."}
        
        print("Running complete independence analysis...")
        
        results = {
            'data_summary': self._get_data_summary(),
            'correlation_analysis': self.perform_correlation_analysis(),
            'independence_test': self.perform_independence_test(),
            'group_comparison': self.perform_group_comparison_test(),
            'network_analysis': self.perform_network_analysis()
        }
        
        # Overall conclusion
        results['overall_conclusion'] = self._generate_overall_conclusion(results)
        
        self.results = results
        return results
    
    def _get_data_summary(self) -> Dict[str, Any]:
        """Get summary statistics of the data"""
        return {
            'total_politicians': len(self.politicians),
            'connection_stats': {
                'mean': float(np.mean(self.connection_counts)),
                'median': float(np.median(self.connection_counts)),
                'std': float(np.std(self.connection_counts)),
                'min': int(np.min(self.connection_counts)),
                'max': int(np.max(self.connection_counts))
            },
            'funding_stats': {
                'mean': float(np.mean(self.funding_amounts)),
                'median': float(np.median(self.funding_amounts)),
                'std': float(np.std(self.funding_amounts)),
                'min': float(np.min(self.funding_amounts)),
                'max': float(np.max(self.funding_amounts))
            }
        }
    
    def _interpret_correlation(self, correlation: float, p_value: float) -> str:
        """Interpret correlation coefficient and p-value"""
        if p_value >= 0.05:
            return f"No significant correlation found (r={correlation:.3f}, p={p_value:.3f})"
        
        abs_corr = abs(correlation)
        strength = "weak" if abs_corr < 0.3 else "moderate" if abs_corr < 0.7 else "strong"
        direction = "positive" if correlation > 0 else "negative"
        
        return f"Significant {strength} {direction} correlation (r={correlation:.3f}, p={p_value:.3f})"
    
    def _interpret_independence_test(self, p_value: float, cramers_v: float) -> str:
        """Interpret chi-square independence test results"""
        if p_value >= 0.05:
            return f"Variables appear to be independent (p={p_value:.3f})"
        
        effect_size = "small" if cramers_v < 0.1 else "medium" if cramers_v < 0.3 else "large"
        return f"Variables are significantly dependent with {effect_size} effect size (p={p_value:.3f}, Cramér's V={cramers_v:.3f})"
    
    def _interpret_group_comparison(self, p_value: float, group_stats: Dict) -> str:
        """Interpret group comparison test results"""
        if p_value >= 0.05:
            return f"No significant difference in funding across connection groups (p={p_value:.3f})"
        
        # Find which group has highest mean funding
        highest_group = max(group_stats.keys(), key=lambda k: group_stats[k]['mean'])
        return f"Significant differences found (p={p_value:.3f}). {highest_group} connection group has highest average funding."
    
    def _interpret_network_analysis(self, centrality_corr: Dict, network_stats: Dict) -> str:
        """Interpret network analysis results"""
        significant_measures = [measure for measure, data in centrality_corr.items() if data['significant']]
        
        if not significant_measures:
            return "No significant correlations found between network centrality measures and funding"
        
        strongest_measure = max(centrality_corr.keys(), 
                              key=lambda k: abs(centrality_corr[k]['correlation']))
        strongest_corr = centrality_corr[strongest_measure]['correlation']
        
        return f"Network position influences funding. Strongest correlation with {strongest_measure} centrality (r={strongest_corr:.3f})"
    
    def _generate_overall_conclusion(self, results: Dict) -> str:
        """Generate overall conclusion about independence"""
        conclusions = []
        
        # Check correlation analysis
        pearson_sig = results['correlation_analysis'].get('pearson', {}).get('significant', False)
        spearman_sig = results['correlation_analysis'].get('spearman', {}).get('significant', False)
        
        # Check independence test
        chi2_sig = results['independence_test'].get('significant', False)
        
        # Check group comparison
        kruskal_sig = results['group_comparison'].get('kruskal_wallis', {}).get('significant', False)
        
        if pearson_sig or spearman_sig:
            conclusions.append("Direct correlation detected between connections and funding")
        
        if chi2_sig:
            conclusions.append("Statistical dependence confirmed by chi-square test")
        
        if kruskal_sig:
            conclusions.append("Significant funding differences across connection levels")
        
        if not conclusions:
            return "INDEPENDENT: No significant evidence of dependence between political connections and funding amounts"
        else:
            return f"DEPENDENT: {'; '.join(conclusions)}. Political connections and funding are NOT independent."
    
    def export_results(self, output_file: str = "independence_analysis_results.json") -> bool:
        """
        Export analysis results to JSON file
        
        Args:
            output_file: Output file path
            
        Returns:
            bool: True if successful
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False)
            
            print(f"Results exported to {output_file}")
            return True
            
        except Exception as e:
            print(f"Error exporting results: {e}")
            return False
    
    def print_summary(self) -> None:
        """Print a summary of the analysis results"""
        if not self.results:
            print("No analysis results available. Run analysis first.")
            return
        
        print("\n" + "="*60)
        print("POLITICAL INDEPENDENCE ANALYSIS SUMMARY")
        print("="*60)
        
        # Data summary
        summary = self.results['data_summary']
        print(f"\nData Overview:")
        print(f"  Politicians analyzed: {summary['total_politicians']}")
        print(f"  Average connections: {summary['connection_stats']['mean']:.1f}")
        print(f"  Average funding: ${summary['funding_stats']['mean']:,.0f}")
        
        # Main conclusion
        print(f"\nOVERALL CONCLUSION:")
        print(f"  {self.results['overall_conclusion']}")
        
        # Detailed results
        print(f"\nDetailed Results:")
        
        # Correlation
        corr = self.results['correlation_analysis']
        if 'pearson' in corr:
            p_corr = corr['pearson']['correlation']
            p_sig = "YES" if corr['pearson']['significant'] else "NO"
            print(f"  Pearson Correlation: r={p_corr:.3f}, Significant: {p_sig}")
        
        # Independence test
        indep = self.results['independence_test']
        if 'p_value' in indep:
            chi2_sig = "YES" if indep['significant'] else "NO"
            print(f"  Chi-square Independence: p={indep['p_value']:.3f}, Dependent: {chi2_sig}")
        
        # Group comparison
        group = self.results['group_comparison']
        if 'kruskal_wallis' in group:
            kw_sig = "YES" if group['kruskal_wallis']['significant'] else "NO"
            print(f"  Group Differences: p={group['kruskal_wallis']['p_value']:.3f}, Significant: {kw_sig}")
        
        print("\n" + "="*60)