#!/usr/bin/env python
import argparse
import pandas as pd

def load_data(filename: str) -> pd.DataFrame:
    return pd.read_csv(filename)

def sort_data(df: pd.DataFrame) -> pd.DataFrame: 
    headers=list(df.columns.values)
    return data.sort_values(by=headers)

def write_data(df: pd.DataFrame, filename: str):
    df.to_csv(filename)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_filename")
    parser.add_argument("output_filename")
    args = parser.parse_args()
    
    data = load_data(args.input_filename)
    data = sort_data(data)
    write_data(data, args.output_filename)
