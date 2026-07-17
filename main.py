import os
from fastapi import FastAPI, UploadFile, File, HTTPException
import shutil

from extract_pdf_text import extract_pdf_text
from transaction_parser import parse_transactions
from csv_manager import save_transactions_csv
from validator import is_bank_statement
from history_manager import (
    create_history_folder,
    create_request_folder,
    save_error_file,
    cleanup_history,
)
from logger import logger

app = FastAPI()


@app.post(
    "/parse-bank-statement",
    summary="Parse Bank Statement",
    description="Upload a bank statement PDF and extract all transactions.",
)
async def parse_bank_statement(file: UploadFile = File(...)) -> dict:
    """
    Upload a bank statement PDF, extract transactions,
    generate a CSV file, and return the transactions as JSON.
    """

    logger.info(f"Received request: {file.filename}")
    create_history_folder()
    request_folder = create_request_folder()
    cleanup_history()
    try:
        input_pdf_path = "input/statement.pdf"

        with open(input_pdf_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        logger.info(f"Uploaded file saved: {file.filename}")

        history_pdf_path = os.path.join(request_folder, "statement.pdf")

        shutil.copy(input_pdf_path, history_pdf_path)

        logger.info("PDF saved in history folder.")

        text = extract_pdf_text(input_pdf_path)
        logger.info("PDF text extracted successfully.")

        if not is_bank_statement(text):

            logger.error("Uploaded document is not a bank statement.")

            error_message = "Uploaded PDF is not a valid bank statement."

            save_error_file(request_folder, error_message)

            raise HTTPException(status_code=400, detail=error_message)

        transactions = parse_transactions(text)
        logger.info(f"Parsed {len(transactions)} transactions.")

        if len(transactions) == 0:

            error_message = "No bank transactions found."

            save_error_file(request_folder, error_message)

            raise HTTPException(status_code=400, detail=error_message)

        output_csv_path = "output/transactions.csv"

        save_transactions_csv(transactions, output_csv_path)

        logger.info("CSV file generated successfully.")

        history_csv_path = os.path.join(request_folder, "transactions.csv")

        shutil.copy(output_csv_path, history_csv_path)

        logger.info("CSV saved in history folder.")

        return {"transactions": transactions}

    except HTTPException:
        raise
    except Exception as e:

        logger.exception("Unexpected error while processing bank statement.")

        save_error_file(request_folder, str(e))

        raise HTTPException(status_code=500, detail="Internal Server Error")
