from openextract.extractor import extract_invoice


invoice_text = """
Invoice Number: INV-2026-001
Vendor: Acme Supplies
Date: 2026-12-01
Total: 1,250.50
Currency: USD
"""

invoice = extract_invoice(invoice_text)

print("OpenExtract - Basic Invoice Extraction")
print("---------------------------------------")
print(invoice.model_dump_json(indent=2))