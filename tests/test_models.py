
from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from openextract.models import InvoiceExtraction


def test_valid_invoice():
    invoice = InvoiceExtraction(
        invoice_number="INV-2026-001",
        vendor_name="Acme Supplies",
        invoice_date="2026-12-01",
        total_amount="1250.50",
        currency="USD",
    )

    assert invoice.invoice_number == "INV-2026-001"
    assert invoice.vendor_name == "Acme Supplies"
    assert invoice.invoice_date == date(2026, 12, 1)
    assert invoice.total_amount == Decimal("1250.50")
    assert invoice.missing_fields == []


def test_missing_fields_are_calculated_automatically():
    invoice = InvoiceExtraction()

    assert invoice.missing_fields == [
        "invoice_number",
        "vendor_name",
        "invoice_date",
        "total_amount",
        "currency",
    ]


def test_negative_total_is_rejected():
    with pytest.raises(ValidationError):
        InvoiceExtraction(total_amount="-100")


def test_missing_fields_update_when_invoice_changes():
    invoice = InvoiceExtraction()

    invoice.vendor_name = "Acme Supplies"
    invoice.total_amount = Decimal("1250.50")

    assert invoice.missing_fields == [
        "invoice_number",
        "invoice_date",
        "currency",
    ]


def test_identifies_missing_invoice_fields():
    invoice = InvoiceExtraction(
        vendor_name="Acme Supplies",
        total_amount="1250.50",
    )

    assert invoice.identify_missing_fields() == [
        "invoice_number",
        "invoice_date",
        "currency",
    ]
