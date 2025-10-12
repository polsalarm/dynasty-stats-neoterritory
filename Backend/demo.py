#!/usr/bin/env python3
"""
Simple demonstration script for Political Independence Testing

This script shows how to use the PoliticalIndependenceAnalyzer to test
whether political connections and funding amounts are independent.
"""

import os
import sys

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from models.political_independence_tester import PoliticalIndependenceAnalyzer


def main():
    print("Political Independence Testing - Demo")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = PoliticalIndependenceAnalyzer()
    
    # Use sample data
    data_file = "data/sample_political_data.json"
    
    if not os.path.exists(data_file):
        print(f"Error: Sample data file '{data_file}' not found.")
        print("Please make sure the sample data file exists.")
        return
    
    # Load data
    print(f"Loading data from '{data_file}'...")
    success = analyzer.load_political_data(data_file)
    
    if not success:
        print("Failed to load data!")
        return
    
    # Run complete analysis
    print("\nRunning independence analysis...")
    results = analyzer.run_complete_analysis()
    
    # Print results summary
    analyzer.print_summary()
    
    # Export results
    print("\nExporting detailed results...")
    analyzer.export_results("demo_results.json")
    
    print("\nDemo completed! Check 'demo_results.json' for detailed results.")


if __name__ == "__main__":
    main()