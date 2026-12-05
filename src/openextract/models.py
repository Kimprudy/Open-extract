
from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field, computed_field


class InvoiceExtraction(BaseModel):
    """Structured representation of extracted invoice information."""

    invoice_number: Optional[str] = None
    vendor_name: Optional[str] = None
    invoice_date: Optional[date] = None

    total_amount: Optional[Decimal] = Field(
        default=None,
        ge=0,
        description="Total invoice amount. Must not be negative.",
    )

    currency: Optional[str] = None

    def identify_missing_fields(self) -> list[str]:
        """Identify required invoice fields that are missing."""

        required_fields = [
            "invoice_number",
            "vendor_name",
            "invoice_date",
            "total_amount",
            "currency",
        ]

        return [
            field
            for field in required_fields
            if getattr(self, field) is None
        ]

    @computed_field
    @property
    def missing_fields(self) -> list[str]:
        """Automatically calculated list of missing invoice fields."""

        return self.identify_missing_fields()
