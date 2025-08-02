import pandas as pd
import sys

EXCEL_FILE_PATH = '/home/ubuntu/attachments/7f1016ca-b19b-4e62-8222-b91fbf9915cc/Original_Bench+capacity+Jun+24.xlsx'

try:
    df = pd.read_excel(EXCEL_FILE_PATH)
    
    print("=== EXAMINING 'Bench Category' COLUMN ===")
    
    if 'Bench Category' in df.columns:
        print(f"✅ 'Bench Category' column found!")
        print(f"Total rows: {len(df)}")
        
        unique_values = df['Bench Category'].unique()
        print(f"\nUnique 'Bench Category' values: {unique_values}")
        
        value_counts = df['Bench Category'].value_counts(dropna=False)
        print(f"\nValue counts:")
        for value, count in value_counts.items():
            print(f"  '{value}': {count}")
        
        target_values = ["To Move To Non-Available", "Usable Bench", "Non-Available Bench"]
        print(f"\nChecking for target values:")
        for target in target_values:
            if target in unique_values:
                count = value_counts.get(target, 0)
                print(f"  ✅ '{target}': {count} records")
            else:
                print(f"  ❌ '{target}': NOT FOUND")
                
    else:
        print("❌ 'Bench Category' column not found!")
        print("Available columns:")
        for col in df.columns:
            print(f"  - {col}")
            
except Exception as e:
    print(f"Error loading Excel file: {e}")
