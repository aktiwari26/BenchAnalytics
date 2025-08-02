import pandas as pd

EXCEL_FILE_PATH = '/home/ubuntu/attachments/7f1016ca-b19b-4e62-8222-b91fbf9915cc/Original_Bench+capacity+Jun+24.xlsx'

try:
    df = pd.read_excel(EXCEL_FILE_PATH)
    
    print("=== CHECKING FOR OPPORTUNITIES GIVEN COLUMN ===")
    
    if 'Opportunities Given' in df.columns:
        print("⚠️  'Opportunities Given' column ALREADY EXISTS in the data!")
        print(f"Sample values: {df['Opportunities Given'].dropna().head(5).tolist()}")
        print(f"Value counts: {df['Opportunities Given'].value_counts().head()}")
    else:
        print("✅ 'Opportunities Given' column does NOT exist - safe to create")
    
    if 'No Of Evaluation' in df.columns:
        print(f"\n'No Of Evaluation' column exists:")
        print(f"Sample values: {df['No Of Evaluation'].dropna().head(5).tolist()}")
        print(f"Value counts: {df['No Of Evaluation'].value_counts().head()}")
        
except Exception as e:
    print(f"Error loading Excel file: {e}")
