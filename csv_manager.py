import pandas as pd


def save_transactions_csv(
    transactions: list[dict],
    output_path: str
) -> None:
    """
    Save parsed transactions to a CSV file.
    """

    df = pd.DataFrame(transactions)

    df.to_csv(output_path, index=False)