import pandas as pd
import numpy as np

# Lexical Analysis - Token Density Indicator
# Registration: RA2311026050199
# Name: K.Avinash

# Case Study: Compiler Development Team - Lexical Analysis Logs
# Task: Derive Token_Density feature and create Is_Token_Heavy flag

class TokenDensityAnalyzer:
    def __init__(self, threshold=5):
        """Initialize the analyzer with a density threshold"""
        self.threshold = threshold
        self.df = None
    
    def load_data(self, data_dict):
        """Load lexical analysis data from dictionary"""
        self.df = pd.DataFrame(data_dict)
        return self.df
    
    def compute_token_density(self):
        """Calculate token density (tokens per line) for each file"""
        self.df['Token_Density'] = self.df['Total_Tokens'] / self.df['Total_Lines']
        return self.df
    
    def generate_flag(self):
        """Generate Is_Token_Heavy flag based on threshold"""
        self.df['Is_Token_Heavy'] = self.df['Token_Density'] > self.threshold
        # Convert boolean to readable format
        self.df['Is_Token_Heavy'] = self.df['Is_Token_Heavy'].map({True: 'TRUE', False: 'FALSE'})
        return self.df
    
    def get_summary(self):
        """Get statistical summary of token density"""
        return {
            'Mean_Density': self.df['Token_Density'].mean(),
            'Max_Density': self.df['Token_Density'].max(),
            'Min_Density': self.df['Token_Density'].min(),
            'Heavy_Files': (self.df['Is_Token_Heavy'] == 'TRUE').sum(),
            'Total_Files': len(self.df)
        }
    
    def analyze(self, data_dict):
        """Complete analysis pipeline"""
        self.load_data(data_dict)
        self.compute_token_density()
        self.generate_flag()
        return self.df


# Sample Data - Lexical Analysis Logs from Multiple Source Files
sample_data = {
    'File_Name': [
        'parser.c',
        'lexer.c',
        'main.c',
        'utils.c',
        'compiler.c'
    ],
    'Total_Tokens': [
        450,
        380,
        125,
        95,
        620
    ],
    'Total_Lines': [
        65,
        55,
        30,
        22,
        85
    ]
}

# Main execution
if __name__ == "__main__":
    print("=" * 70)
    print("LEXICAL ANALYSIS - TOKEN DENSITY INDICATOR")
    print("=" * 70)
    print()
    
    # Initialize analyzer with threshold = 5
    analyzer = TokenDensityAnalyzer(threshold=5)
    
    # Perform analysis
    result_df = analyzer.analyze(sample_data)
    
    # Display results
    print("--- DETAILED ANALYSIS ---\n")
    print(result_df.to_string(index=False))
    print()
    
    # Display summary statistics
    summary = analyzer.get_summary()
    print("\n--- SUMMARY STATISTICS ---")
    print(f"Mean Token Density: {summary['Mean_Density']:.2f}")
    print(f"Max Token Density: {summary['Max_Density']:.2f}")
    print(f"Min Token Density: {summary['Min_Density']:.2f}")
    print(f"Number of Token-Heavy Files: {summary['Heavy_Files']} / {summary['Total_Files']}")
    print()
    
    # Filter and display heavy files
    heavy_files = result_df[result_df['Is_Token_Heavy'] == 'TRUE'][['File_Name', 'Token_Density']]
    print("--- TOKEN-HEAVY FILES (Threshold: 5.0) ---")
    if len(heavy_files) > 0:
        print(heavy_files.to_string(index=False))
    else:
        print("No token-heavy files found.")
    print()
    
    print("=" * 70)
