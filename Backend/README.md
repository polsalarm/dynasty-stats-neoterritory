# Political Independence Testing Application

A statistical analysis tool to test independence between political connections and funding amounts using network analysis and statistical tests.

## Overview

This backend application tests whether political connections and funding are independent or correlated. It provides:

- **Statistical Independence Testing**: Chi-square, correlation, and group comparison tests
- **Network Analysis**: Centrality measures and their relationship to funding
- **Political Network Modeling**: Analysis of connections between politicians
- **Command-Line Interface**: Easy-to-use CLI for batch processing

## Key Features

- Load politician data from JSON files
- Test statistical independence between connections and funding
- Perform correlation analysis (Pearson and Spearman)
- Group comparison testing across connection levels
- Network centrality analysis
- Export detailed results to JSON

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Interface

```bash
# Basic analysis
python political_independence_cli.py data/sample_political_data.json

# Verbose output with export
python political_independence_cli.py data/politicians.json --verbose --export

# Custom output file
python political_independence_cli.py data/politicians.json --output my_results.json
```

### Python Script

```python
from app.models.political_independence_tester import PoliticalIndependenceAnalyzer

# Initialize analyzer
analyzer = PoliticalIndependenceAnalyzer()

# Load data
analyzer.load_political_data("data/politicians.json")

# Run analysis
results = analyzer.run_complete_analysis()

# Print summary
analyzer.print_summary()
```

### Demo

Run the demo script to see the analysis in action:

```bash
python demo.py
```

## Research Context

This application is based on the research paper "Independence-Driven Data Modeling: A Markov-Based Approach to Reducing Hidden Dependencies in Dynastic and Corruption-Prone Systems through Isolating Nodes with Strong Political Network in the Philippines" by Balbarosa, De Leon, Santander, Yapchulay, and Dacalan (2025).

The framework aims to promote fairness and objectivity by decoupling data from non-essential relationships, particularly in governance, power structures, and public service systems.

## License

©2025 NeoTerritory. All Rights Reserved.