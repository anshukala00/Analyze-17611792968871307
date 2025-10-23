import pandas as pd


def main():
    # Read the CSV file (converted from data.xlsx)
    df = pd.read_csv('data.csv')

    # Example processing: group by 'Category' and sum 'Amount' column
    # Adjust column names as per actual data.xlsx
    if 'Category' in df.columns and 'Amount' in df.columns:
        result = df.groupby('Category')['Amount'].sum().reset_index()
    else:
        # Fallback: output the whole dataframe as JSON
        result = df

    # Convert result to JSON
    result_json = result.to_json(orient='records', indent=4)

    # Output JSON to stdout
    print(result_json)


if __name__ == '__main__':
    main()
