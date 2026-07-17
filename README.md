# Bank Statement Parser API

A FastAPI-based application that extracts transactions from digital bank statement PDFs, validates the extracted data, and exports the results as CSV and JSON.

## Project Description

Bank Statement Parser API is a Python-based backend service developed during a Python Development Internship.

The application accepts a bank statement PDF through a REST API, extracts transaction data using PyMuPDF, validates the extracted information, converts it into structured records, exports the results as a CSV file, and returns the transactions in JSON format.

The project is designed using a modular architecture with separate components for PDF extraction, transaction parsing, validation, CSV generation, logging, and request history management.

## Features

- Upload bank statement PDFs using FastAPI
- Extract text from digital PDFs using PyMuPDF
- Parse transactions using regular expressions
- Validate extracted transactions
- Export transactions to CSV
- Return transactions as JSON
- Automatic request history management
- Automatic error reporting
- Application logging
- Modular and maintainable architecture

## Project Architecture

```text
                Client
                   │
                   ▼
          FastAPI REST API
                   │
                   ▼
            PDF Upload Handler
                   │
                   ▼
          PyMuPDF Text Extraction
                   │
                   ▼
         Transaction Parser
                   │
                   ▼
      Transaction Validation
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
   CSV Generator       JSON Response
         │
         ▼
 History Management
         │
         ▼
     Application Logs
```

## Project Structure

```text
python-service/
│
├── history/                # Stores request history
├── images/                 # Temporary PDF page images
├── input/                  # Uploaded PDF files
├── logs/                   # Application logs
├── output/                 # Generated CSV and text files
│
├── main.py                 # FastAPI entry point
├── extract_pdf_text.py     # Extract text from digital PDFs
├── pdf_to_images.py        # Convert PDF pages to images
├── transaction_parser.py   # Parse transactions
├── validator.py            # Validate bank statements and transactions
├── csv_manager.py          # Export transactions to CSV
├── history_manager.py      # Manage request history
├── logger.py               # Configure logging
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming language |
| FastAPI | REST API framework |
| PyMuPDF | Digital PDF text extraction |
| pdf2image | Convert PDF pages into images |
| Tesseract OCR | OCR support for scanned PDFs *(prepared for future integration)* |
| Pandas | CSV generation |
| Uvicorn | ASGI server |
| Python Logging | Application logging |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yashprajapati03/bank-statement-parser-api.git
cd bank-statement-parser-api/python-service
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```
> **Note**
>
> For scanned PDF support, Tesseract OCR and Poppler must be installed and configured. The current API processes digital PDFs using PyMuPDF.


## Running the Application

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

After the server starts, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoint

### Parse Bank Statement

**Endpoint**

```http
POST /parse-bank-statement
```

**Content-Type**

```text
multipart/form-data
```

**Request Parameter**

| Parameter | Type | Description |
|----------|------|-------------|
| file | PDF File | Digital bank statement PDF |

## Sample Request

Using cURL:

```bash
curl -X POST "http://127.0.0.1:8000/parse-bank-statement" \
-F "file=@statement.pdf"
```

Or upload the PDF directly from the Swagger UI available at:

```text
http://127.0.0.1:8000/docs
```

## Sample Bank Statements

The repository includes sample bank statement PDFs for testing.

```text
samples/
├── sample_statement1.pdf
├── sample_statement2.pdf
└── sample_statement3.pdf
```

These sample PDFs can be uploaded directly through the FastAPI Swagger UI or by using the API endpoint.


## Sample Response

```json
{
    "transactions": [
        {
            "Date": "01/04/2025",
            "Description": "Opening Balance",
            "Amount": null,
            "Balance": "50000.00"
        },
        {
            "Date": "02/04/2025",
            "Description": "ATM Withdrawal",
            "Amount": "1000.00",
            "Balance": "49000.00"
        }
    ]
}
```

## Project Workflow

```text
Client Uploads PDF
        │
        ▼
FastAPI Receives Request
        │
        ▼
Save Uploaded PDF
        │
        ▼
Extract Text using PyMuPDF
        │
        ▼
Validate Bank Statement
        │
        ▼
Split into Transaction Blocks
        │
        ▼
Parse Transactions
        │
        ▼
Validate Transactions
        │
        ▼
Generate CSV
        │
        ├────────► Save Request History
        │
        ├────────► Write Application Logs
        │
        ▼
Return JSON Response
```

## Future Improvements

- Support scanned PDF bank statements using Tesseract OCR.
- Detect bank type automatically.
- Support additional bank statement layouts.
- Export transactions to Excel format.
- Store parsed transactions in a database.
- Add authentication and authorization.
- Deploy the API using Docker.
- Add automated unit tests.

## Author

**Yash Prajapati**

Python Development Internship Project

GitHub: https://github.com/yashprajapati03