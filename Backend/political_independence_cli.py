#!/usr/bin/env python3
"""
Political Independence Testing CLI

Command-line interface for testing independence between political connections and funding.
"""

import sys
import argparse
import json
import os
from pathlib import Path

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from models.political_independence_tester import PoliticalIndependenceAnalyzer


def main():
    parser = argparse.ArgumentParser(
        description="Test independence between political connections and funding amounts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python political_independence_cli.py data/sample_political_data.json
  python political_independence_cli.py data/politicians.json --output results.json
  python political_independence_cli.py data/politicians.json --verbose --export
        """
    )
    
    parser.add_argument(
        'data_file',
        help='Path to JSON file containing political data'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output file for detailed results (JSON format)',
        default='independence_results.json'
    )
    
    parser.add_argument(
        '--export', '-e',
        action='store_true',
        help='Export detailed results to JSON file'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show detailed analysis output'
    )
    
    parser.add_argument(
        '--connection-bins',
        type=int,
        default=3,
        help='Number of bins for connection counts in chi-square test (default: 3)'
    )
    
    parser.add_argument(
        '--funding-bins', 
        type=int,
        default=3,
        help='Number of bins for funding amounts in chi-square test (default: 3)'
    )
    
    args = parser.parse_args()
    
    # Check if data file exists
    if not os.path.exists(args.data_file):
        print(f"Error: Data file '{args.data_file}' not found.")
        sys.exit(1)
    
    # Initialize analyzer
    analyzer = PoliticalIndependenceAnalyzer()
    
    # Load data
    print(f"Loading political data from '{args.data_file}'...")
    success = analyzer.load_political_data(args.data_file)
    
    if not success:
        print("Error: Failed to load political data. Please check file format.")
        sys.exit(1)
    
    # Run analysis
    print("Running independence analysis...")
    results = analyzer.run_complete_analysis()
    
    if 'error' in results:
        print(f"Analysis error: {results['error']}")
        sys.exit(1)
    
    # Print summary
    analyzer.print_summary()
    
    # Show detailed results if verbose
    if args.verbose:
        print_detailed_results(results)
    
    # Export results if requested
    if args.export:
        print(f"\nExporting detailed results to '{args.output}'...")
        success = analyzer.export_results(args.output)
        if success:
            print(f"Results successfully exported to '{args.output}'")
        else:
            print(f"Failed to export results to '{args.output}'")
    
    print("\nAnalysis complete.")


def print_detailed_results(results):
    """Print detailed analysis results"""
    print("\n" + "="*80)
    print("DETAILED ANALYSIS RESULTS")
    print("="*80)
    
    # Correlation Analysis
    print("\n📊 CORRELATION ANALYSIS")
    print("-" * 50)
    corr_results = results.get('correlation_analysis', {})
    
    if 'pearson' in corr_results:
        p = corr_results['pearson']
        print(f"Pearson Correlation:")
        print(f"  Coefficient: {p['correlation']:.4f}")
        print(f"  P-value: {p['p_value']:.4f}")
        print(f"  Significant: {'YES' if p['significant'] else 'NO'}")
        print(f"  Interpretation: {p['interpretation']}")
    
    if 'spearman' in corr_results:
        s = corr_results['spearman']
        print(f"\nSpearman Correlation:")
        print(f"  Coefficient: {s['correlation']:.4f}")
        print(f"  P-value: {s['p_value']:.4f}")
        print(f"  Significant: {'YES' if s['significant'] else 'NO'}")
        print(f"  Interpretation: {s['interpretation']}")
    
    # Independence Test
    print("\n🔬 CHI-SQUARE INDEPENDENCE TEST")
    print("-" * 50)
    indep_results = results.get('independence_test', {})
    
    if 'chi2_statistic' in indep_results:
        print(f"Chi-square statistic: {indep_results['chi2_statistic']:.4f}")
        print(f"P-value: {indep_results['p_value']:.4f}")
        print(f"Degrees of freedom: {indep_results['degrees_of_freedom']}")
        print(f"Cramér's V (effect size): {indep_results['cramers_v']:.4f}")
        print(f"Variables are dependent: {'YES' if indep_results['significant'] else 'NO'}")
        print(f"Interpretation: {indep_results['interpretation']}")
        
        # Show contingency table
        if 'contingency_table' in indep_results:
            print(f"\nContingency Table:")
            table = indep_results['contingency_table']
            for row_name, row_data in table.items():
                print(f"  {row_name}: {dict(row_data)}")
    
    # Group Comparison
    print("\n📈 GROUP COMPARISON TEST")
    print("-" * 50)
    group_results = results.get('group_comparison', {})
    
    if 'kruskal_wallis' in group_results:
        kw = group_results['kruskal_wallis']
        print(f"Kruskal-Wallis Test:")
        print(f"  Statistic: {kw['statistic']:.4f}")
        print(f"  P-value: {kw['p_value']:.4f}")
        print(f"  Significant differences: {'YES' if kw['significant'] else 'NO'}")
    
    if 'group_statistics' in group_results:
        print(f"\nGroup Statistics:")
        for group_name, stats in group_results['group_statistics'].items():
            print(f"  {group_name} Connections:")
            print(f"    Count: {stats['count']}")
            print(f"    Mean funding: ${stats['mean']:,.0f}")
            print(f"    Median funding: ${stats['median']:,.0f}")
            print(f"    Std deviation: ${stats['std']:,.0f}")
    
    if 'pairwise_comparisons' in group_results:
        print(f"\nPairwise Comparisons (Mann-Whitney U):")
        for comparison, data in group_results['pairwise_comparisons'].items():
            sig_text = "Significant" if data['significant'] else "Not significant"
            print(f"  {comparison}: p={data['p_value']:.4f} ({sig_text})")
    
    # Network Analysis
    print("\n🕸️ NETWORK ANALYSIS")
    print("-" * 50)
    network_results = results.get('network_analysis', {})
    
    if 'network_statistics' in network_results:
        stats = network_results['network_statistics']
        print(f"Network Statistics:")
        print(f"  Nodes (Politicians): {stats['nodes']}")
        print(f"  Edges (Connections): {stats['edges']}")
        print(f"  Network density: {stats['density']:.4f}")
        print(f"  Average clustering: {stats['average_clustering']:.4f}")
        print(f"  Connected components: {stats['connected_components']}")
    
    if 'centrality_funding_correlations' in network_results:
        print(f"\nCentrality-Funding Correlations:")
        for measure, data in network_results['centrality_funding_correlations'].items():
            sig_text = "Significant" if data['significant'] else "Not significant"
            print(f"  {measure.capitalize()}: r={data['correlation']:.4f}, p={data['p_value']:.4f} ({sig_text})")


if __name__ == "__main__":
    main()