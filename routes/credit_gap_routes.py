from flask import Blueprint, request

from services.credit_gap_service import CreditGapService
from utils.response import success


credit_gap_bp = Blueprint(
    "credit_gaps",
    __name__
)

credit_gap_service = CreditGapService()


@credit_gap_bp.post("/customers/<int:customer_id>/credit-gaps")
def create_credit_gap(customer_id):
    """
    Create a credit gap for a customer.
    """
    data = request.get_json(silent=True) or {}

    gap = credit_gap_service.create_credit_gap(
        customer_id,
        data
    )

    return success(
        data=gap,
        message="Credit gap created successfully.",
        status=201
    )


@credit_gap_bp.patch("/credit-gaps/<int:gap_id>/resolve")
def resolve_credit_gap(gap_id):
    """
    Resolve a credit gap.
    """
    gap = credit_gap_service.resolve_credit_gap(gap_id)

    return success(
        data=gap,
        message="Credit gap resolved successfully."
    )