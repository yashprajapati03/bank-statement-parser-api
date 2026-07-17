import re
from validator import validate_transaction

DATE_PATTERN = re.compile(r"^\d{2}/\d{2}/\d{4}")

AMOUNT_PATTERN = re.compile(r"^[\d,]+(?:\.\d+)?$")


def parse_block(block: list[str]) -> dict | None:
    """
    Parse a transaction block into a transaction dictionary.
    """

    if not block:
        return None

    first_line = block[0]

    date_match = DATE_PATTERN.match(first_line)
    if not date_match:
        return None

    date = date_match.group()

    # First line description
    description = first_line[len(date) :].strip()

    # Remaining lines
    body = block[1:]

    # Find all numeric lines
    numeric_indexes = []

    for i, line in enumerate(body):
        if AMOUNT_PATTERN.fullmatch(line):
            numeric_indexes.append(i)

    amount = None
    balance = None

    if len(numeric_indexes) >= 2:
        amount = body[numeric_indexes[-2]]
        balance = body[numeric_indexes[-1]]

    elif len(numeric_indexes) == 1:
        balance = body[numeric_indexes[-1]]

    # Handle Opening Balance
    if "OPENING BALANCE" in description.upper():

        if amount == balance:
            amount = None

    # Build description from everything except Amount & Balance
    description_parts = [description]

    for i, line in enumerate(body):

        if amount is not None and i == numeric_indexes[-2]:
            continue

        if balance is not None and i == numeric_indexes[-1]:
            continue

        description_parts.append(line)

    description = " ".join(description_parts).strip()
    description = description.strip()

    if "OPENING BALANCE" in description.upper() and balance:
        description = description.replace(balance, "").strip()

    return {
        "Date": date,
        "Description": description,
        "Amount": amount,
        "Balance": balance,
    }


def split_into_blocks(lines: list[str]) -> list[list[str]]:
    """
    Split extracted text into individual transaction blocks.
    """

    blocks = []
    current_block = []

    inside_transactions = False

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # -----------------------------
        # Ignore everything before table
        # -----------------------------
        if not inside_transactions:

            if line.lower() == "date":
                inside_transactions = True

            continue

        # -----------------------------
        # Ignore table header lines
        # -----------------------------
        if line.lower() in (
            "narration",
            "debit (inr)",
            "credit (inr)",
            "balance (inr)",
        ):
            continue

        # -----------------------------
        # Stop when footer starts
        # -----------------------------
        footer = line.lower()

        if footer.startswith("this is") or footer.startswith("statement generated"):
            break

        # -----------------------------
        # New transaction begins
        # -----------------------------
        if DATE_PATTERN.match(line):

            if current_block:
                blocks.append(current_block)

            current_block = [line]

        else:
            # Ignore anything before first transaction
            if current_block:
                current_block.append(line)

    # Add last transaction
    if current_block:
        blocks.append(current_block)

    return blocks


def parse_transactions(text: str) -> list[dict]:
    """
    Parse all transactions from the extracted bank statement text.
    """

    # Step 1: Split text into cleaned lines
    lines = text.splitlines()
    lines = [line.strip() for line in lines if line.strip()]

    # Step 2: Split lines into transaction blocks
    blocks = split_into_blocks(lines)

    # Step 3: Parse each block
    transactions = []

    for block in blocks:

        transaction = parse_block(block)

        if validate_transaction(transaction):

            transactions.append(transaction)

    return transactions
