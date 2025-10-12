## Data Format

The application expects a JSON file with the following structure:

```json
{
  "politicians": [
    {
      "id": "POL001",
      "name": "Juan Dela Cruz", 
      "connections": ["POL002", "POL003", "POL004"],
      "funding_amount": 5000000,
      "position": "Mayor",
      "party": "Liberal Party", 
      "district": "District 1",
      "years_in_office": 6
    }
  ]
}
```

### Required Fields
- `id`: Unique politician identifier
- `name`: Politician's name
- `connections`: Array of politician IDs this person is connected to
- `funding_amount`: Amount of funding received (numeric)

### Optional Fields
- `position`: Political position held
- `party`: Political party affiliation
- `district`: Electoral district
- `years_in_office`: Years in current position

## Analysis Methods

### 1. Correlation Analysis
- **Pearson Correlation**: Tests linear relationship between connections and funding
- **Spearman Correlation**: Tests monotonic relationship (rank-based)

### 2. Independence Testing
- **Chi-square Test**: Tests statistical independence using contingency tables
- **Cramér's V**: Measures effect size of association

### 3. Group Comparison
- **Kruskal-Wallis Test**: Compares funding across connection level groups
- **Mann-Whitney U**: Pairwise comparisons between groups

### 4. Network Analysis
- **Centrality Measures**: Degree, betweenness, closeness, eigenvector centrality
- **Network Statistics**: Density, clustering, connectivity
- **Centrality-Funding Correlations**: How network position relates to funding

## Interpretation

The analysis provides several indicators of independence:

- **INDEPENDENT**: No significant correlations or dependencies found
- **DEPENDENT**: Significant relationships detected between connections and funding

### Statistical Significance
- P-values < 0.05 indicate significant relationships
- Effect sizes (correlation coefficients, Cramér's V) indicate strength
- Multiple test confirmation increases confidence in results

## Sample Results

```
POLITICAL INDEPENDENCE ANALYSIS SUMMARY
========================================

Data Overview:
  Politicians analyzed: 20
  Average connections: 2.8
  Average funding: $4,955,000

OVERALL CONCLUSION:
  DEPENDENT: Direct correlation detected between connections and funding; 
  Statistical dependence confirmed by chi-square test. 
  Political connections and funding are NOT independent.

Detailed Results:
  Pearson Correlation: r=0.742, Significant: YES
  Chi-square Independence: p=0.003, Dependent: YES
  Group Differences: p=0.012, Significant: YES
```

## Research Context

This application implements statistical methods to test the hypothesis from the research paper "Independence-Driven Data Modeling: A Markov-Based Approach to Reducing Hidden Dependencies in Dynastic and Corruption-Prone Systems" by analyzing whether political connections truly correlate with funding allocation in political networks.

## License

©2025 NeoTerritory. All Rights Reserved.