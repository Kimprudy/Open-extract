
from datetime import date
from decimal import Decimal

from openextract import extract_invoice


def test_extracts_complete_invoice():
    invoice_text = """
    Invoice Number: INV-2026-001
    Vendor: Acme Supplies
    Date: 2026-12-01
    Total: 1,250.50
    Currency: USD
    """

    invoice = extract_invoice(invoice_text)

    assert invoice.invoice_number == "INV-2026-001"
    assert invoice.vendor_name == "Acme Supplies"
    assert invoice.total_amount == Decimal("1250.50")
    assert invoice.currency == "USD"
    assert invoice.missing_fields == []


def test_identifies_missing_information_in_invoice_text():
    invoice_text = """
    Vendor: Acme Supplies
    Total: 500.00
    Currency: USD
    """

    invoice = extract_invoice(invoice_text)

    assert invoice.vendor_name == "Acme Supplies"
    assert invoice.total_amount == Decimal("500.00")
    assert invoice.missing_fields == [
        "invoice_number",
        "invoice_date",
    ]


def test_ignores_due_date_when_extracting_invoice_date():
    invoice_text = """
    Invoice Number: INV-2026-001
    Due Date: 2027-01-15
    Date: 2026-12-01
    """

    invoice = extract_invoice(invoice_text)

    assert invoice.invoice_date == date(2026, 12, 1)


def test_ignores_subtotal_when_extracting_total_amount():
    invoice_text = """
    Invoice Number: INV-2026-001
    Subtotal: 1,000.00
    Total: 1,250.50
    """

    invoice = extract_invoice(invoice_text)

    assert invoice.total_amount == Decimal("1250.50")


def test_extracts_invoice_date_label_variant():
    invoice = extract_invoice("Invoice Date: 2026-12-01")

    assert invoice.invoice_date == date(2026, 12, 1)


def test_extracts_supplier_label_variant():
    invoice = extract_invoice("Supplier: Acme Supplies")

    assert invoice.vendor_name == "Acme Supplies"


def test_extracts_invoice_total_label_variant():
    invoice = extract_invoice("Invoice Total: 1,250.50")

    assert invoice.total_amount == Decimal("1250.50")


def test_does_not_treat_amount_due_as_total_amount():
    invoice = extract_invoice("Amount Due: 1,250.50")

    assert invoice.total_amount is None


import pytest
from pydantic import ValidationError


def test_rejects_invalid_invoice_date():
    invoice_text = """
    Invoice Number: INV-2026-001
    Vendor: Acme Supplies
    Date: 2026-99-45
    Total: 500.00
    Currency: USD
    """

    with pytest.raises(ValidationError):
        extract_invoice(invoice_text)
