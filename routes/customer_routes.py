from flask import Blueprint, request

from services.customer_service import CustomerService
from utils.response import success


customer_bp = Blueprint(
    "customers",
    __name__,
    url_prefix="/customers"
)

customer_service = CustomerService()


@customer_bp.post("")
def create_customer():
    """
    Create a new customer.
    """
    data = request.get_json(silent=True) or {}

    customer = customer_service.create_customer(data)

    return success(
        data=customer,
        message="Customer created successfully.",
        status=201
    )


@customer_bp.post("/<int:customer_id>/credit-score")
def update_credit_score(customer_id):
    """
    Update a customer's credit score.
    """
    data = request.get_json(silent=True) or {}

    customer = customer_service.update_credit_score(
        customer_id,
        data.get("cibil_score")
    )

    return success(
        data=customer,
        message="Credit score updated successfully."
    )


@customer_bp.get("/<int:customer_id>/credit-profile")
def get_credit_profile(customer_id):
    """
    Get customer's complete credit profile.
    """
    profile = customer_service.get_credit_profile(customer_id)

    return success(data=profile)


@customer_bp.get("/<int:customer_id>/improvement-summary")
def get_improvement_summary(customer_id):
    """
    Get customer's improvement summary.
    """
    summary = customer_service.improvement_summary(customer_id)

    return success(data=summary)