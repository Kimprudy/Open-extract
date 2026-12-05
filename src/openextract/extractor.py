
import re

from openextract.models import InvoiceExtraction


def extract_invoice(text: str) -> InvoiceExtraction:
    """Extract invoice fields from plain text using pattern matching."""

    patterns = {
        "invoice_number": r"^\s*Invoice\s*(?:Number|No\.?|#)\s*[:#]?\s*([A-Z0-9-]+)",
        "vendor_name": r"^\s*(?:Vendor|Supplier)\s*:\s*(.+)",
        "invoice_date": r"^\s*(?:Invoice\s+)?Date\s*:\s*(\d{4}-\d{2}-\d{2})",
        "total_amount": r"^\s*(?:Invoice\s+)?Total\s*:\s*([0-9,]+(?:\.[0-9]{2})?)",
        "currency": r"^\s*Currency\s*:\s*([A-Z]{3})",
    }

    extracted = {}

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)

        if match:
            extracted[field] = match.group(1).strip()

    if "total_amount" in extracted:
        extracted["total_amount"] = extracted["total_amount"].replace(",", "")

    return InvoiceExtraction(**extracted)
