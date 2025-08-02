#!/usr/bin/env python3
"""
Script to examine the Excel data structure for Bench Category and Not Aligned columns
"""

import pandas as pd
import sys

def examine_excel_data():
    excel_path = '/home/ubuntu/attachments/7f1016ca-b19b-4e62-8222-b91fbf9915cc/Original_Bench+capacity+Jun+24.xlsx'
    
    try:
        # Load the Excel file
        df = pd.read_excel(excel_path)
        
        print(f"Total rows: {len(df)}")
        print(f"Total columns: {len(df.columns)}")
        print("\nAll column names:")
        for i, col in enumerate(df.columns, 1):
            print(f"{i:3d}. {col}")
        
        # Check for Bench Category column
        bench_category_cols = [col for col in df.columns if 'bench' in col.lower() and 'category' in col.lower()]
        print(f"\nBench Category related columns: {bench_category_cols}")
        
        if bench_category_cols:
            for col in bench_category_cols:
                print(f"\n{col} unique values:")
                print(df[col].value_counts().head(10))
        
        # Check for Not Aligned column
        not_aligned_cols = [col for col in df.columns if 'not' in col.lower() and 'aligned' in col.lower()]
        print(f"\nNot Aligned related columns: {not_aligned_cols}")
        
        if not_aligned_cols:
            for col in not_aligned_cols:
                print(f"\n{col} unique values:")
                print(df[col].value_counts().head(10))
                
        # Check for any column containing "aligned"
        aligned_cols = [col for col in df.columns if 'aligned' in col.lower()]
        print(f"\nAll columns containing 'aligned': {aligned_cols}")
        
        # Check for any column containing "category"
        category_cols = [col for col in df.columns if 'category' in col.lower()]
        print(f"\nAll columns containing 'category': {category_cols}")
        
        return True
        
    except Exception as e:
        print(f"Error examining Excel data: {e}")
        return False

if __name__ == "__main__":
    examine_excel_data()
