import pandas as pd

EXCEL_FILE_PATH = '/home/ubuntu/attachments/7f1016ca-b19b-4e62-8222-b91fbf9915cc/Original_Bench+capacity+Jun+24.xlsx'

try:
    df = pd.read_excel(EXCEL_FILE_PATH)
    
    print("=== EXAMINING COLUMN CONFLICTS ===")
    
    columns_to_check = ['Opportunities Given', 'Hired/Released', 'Last Project', 'Level', 'Not Aligned', 'Last Project Released', 'Hired_Released']
    
    print(f"Total columns: {len(df.columns)}")
    print(f"Total rows: {len(df)}")
    
    for col in columns_to_check:
        if col in df.columns:
            print(f"✅ '{col}' column EXISTS")
            if col in ['Opportunities Given', 'Hired/Released', 'Last Project']:
                sample_values = df[col].dropna().head(5).tolist()
                print(f"   Sample values: {sample_values}")
        else:
            print(f"❌ '{col}' column NOT FOUND")
    
    if 'Hired/Released' in df.columns:
        print(f"\n⚠️  CONFLICT: 'Hired/Released' column already exists!")
        print(f"   Values: {df['Hired/Released'].value_counts().head()}")
    
    if 'Opportunities Given' in df.columns:
        print(f"\n⚠️  CONFLICT: 'Opportunities Given' column already exists!")
        print(f"   Values: {df['Opportunities Given'].value_counts().head()}")
        
except Exception as e:
    print(f"Error loading Excel file: {e}")
