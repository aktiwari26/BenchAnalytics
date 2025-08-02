import pandas as pd

EXCEL_FILE_PATH = '/home/ubuntu/attachments/7f1016ca-b19b-4e62-8222-b91fbf9915cc/Original_Bench+capacity+Jun+24.xlsx'

try:
    df = pd.read_excel(EXCEL_FILE_PATH)
    
    print("=== SEARCHING FOR PROJECT-RELATED COLUMNS ===")
    
    project_columns = [col for col in df.columns if 'project' in col.lower()]
    
    print(f"Found {len(project_columns)} project-related columns:")
    for col in project_columns:
        print(f"  - {col}")
        sample_values = df[col].dropna().head(3).tolist()
        if sample_values:
            print(f"    Sample values: {sample_values}")
        else:
            print(f"    All values are null/empty")
    
    print(f"\n=== SEARCHING FOR RELEASE-RELATED COLUMNS ===")
    release_columns = [col for col in df.columns if 'release' in col.lower()]
    
    print(f"Found {len(release_columns)} release-related columns:")
    for col in release_columns:
        print(f"  - {col}")
        sample_values = df[col].dropna().head(3).tolist()
        if sample_values:
            print(f"    Sample values: {sample_values}")
        else:
            print(f"    All values are null/empty")
            
except Exception as e:
    print(f"Error loading Excel file: {e}")
