import argparse
import pandas as pd

# https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html
def load_data(filename: str, infer_header: bool, encoding: str, delimiter: str, skiprows: int) -> pd.DataFrame:
    header = 'infer' if infer_header else None
    return pd.read_csv(filename, header=header, encoding=encoding, delimiter=delimiter, skiprows=skiprows)

# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
def sort_data(df: pd.DataFrame) -> pd.DataFrame:
    return data.sort_values(by=list(df.columns))

# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_csv.html
def write_data(df: pd.DataFrame, filename: str):
    df.to_csv(filename, index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_filename", type=str)
    parser.add_argument("output_filename", type=str)
    parser.add_argument("--infer_header", type=bool, default=False)
    parser.add_argument("--encoding", type=str, default="utf_8") # https://docs.python.org/3/library/codecs.html#standard-encodings
    parser.add_argument("--delimiter", type=str, default=";")
    parser.add_argument("--skiprows", type=int, default=0)
    args = parser.parse_args()
    
    data = load_data(args.input_filename, args.infer_header, args.encoding, args.delimiter, args.skiprows)
    data = sort_data(data)
    write_data(data, args.output_filename)
