import re
import io
from pypdf import PdfReader


def extract_fields_from_pdf(file_bytes: bytes) -> dict:
    """
    Extracts loan-relevant fields from a text-based PDF payslip/document.
    Falls back gracefully if fields are not found.
    """
    reader = PdfReader(io.BytesIO(file_bytes))
    text = "\n".join((page.extract_text() or "") for page in reader.pages)

    fields = {}

    income = re.search(r"(?:Gross|Net|Monthly\s+Income|Income)[^\d]*([\d,]+\.?\d*)", text, re.I)
    if income:
        fields["AMT_INCOME_TOTAL"] = float(income.group(1).replace(",", ""))

    credit = re.search(r"(?:Loan|Credit\s+Amount|Requested\s+Amount)[^\d]*([\d,]+\.?\d*)", text, re.I)
    if credit:
        fields["AMT_CREDIT"] = float(credit.group(1).replace(",", ""))

    age = re.search(r"Age[^\d]*(\d{2})", text, re.I)
    if age:
        fields["DAYS_BIRTH"] = -int(age.group(1)) * 365

    employed = re.search(r"(?:Years?\s+Employed|Employment\s+Years)[^\d]*(\d+)", text, re.I)
    if employed:
        fields["DAYS_EMPLOYED"] = -int(employed.group(1)) * 365

    return fields
