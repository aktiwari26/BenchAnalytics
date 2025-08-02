import pandas as pd
import sys

EXCEL_FILE_PATH = '/home/ubuntu/attachments/7f1016ca-b19b-4e62-8222-b91fbf9915cc/Original_Bench+capacity+Jun+24.xlsx'

try:
    df = pd.read_excel(EXCEL_FILE_PATH)
    
    print("=== EXAMINING 'Not Aligned' COLUMN ===")
    
    if 'Not Aligned' in df.columns:
        print(f"✅ 'Not Aligned' column found!")
        print(f"Total rows: {len(df)}")
        
        unique_values = df['Not Aligned'].unique()
        print(f"\nUnique 'Not Aligned' values: {unique_values}")
        
        value_counts = df['Not Aligned'].value_counts(dropna=False)
        print(f"\nValue counts:")
        for value, count in value_counts.items():
            print(f"  '{value}': {count}")
        
        print(f"\nSample rows with 'Not Aligned' values:")
        sample_data = df[['Employee Name', 'Not Aligned']].head(10)
        for idx, row in sample_data.iterrows():
            print(f"  {row['Employee Name']}: {row['Not Aligned']}")
            
    else:
        print("❌ 'Not Aligned' column not found!")
        print("Available columns:")
        for col in df.columns:
            print(f"  - {col}")
            
except Exception as e:
    print(f"Error loading Excel file: {e}")
