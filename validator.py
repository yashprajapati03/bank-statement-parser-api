
BANK_KEYWORDS = [
    "account",
    "statement",
    "balance",
    "transaction",
    "withdrawal",
    "deposit",
    "debit",
    "credit"
]

def is_bank_statement(text)-> bool:
    """
    Check whether the extracted text appears to be
    a bank statement by searching for common keywords.
    """
    text = text.lower()
    match_count = 0

    for keyword in BANK_KEYWORDS:
        if keyword in text:
            match_count += 1

    return match_count >= 3

def validate_transaction(transaction)-> bool:
    """
    Validate that a parsed transaction contains all
    required fields before it is saved.
    """

    if transaction is None:
        return False

    if transaction.get("Date") is None:
        return False

    if not transaction.get("Description", "").strip():
        return False

    return transaction.get("Balance") is not None