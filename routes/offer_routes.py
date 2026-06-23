from flask import Blueprint, request

from services.offer_service import OfferService
from utils.response import success


offer_bp = Blueprint(
    "offers",
    __name__
)

offer_service = OfferService()


@offer_bp.post("/customers/<int:customer_id>/offers")
def create_offer(customer_id):
    """
    Create a loan offer.
    """
    data = request.get_json(silent=True) or {}

    offer = offer_service.create_offer(
        customer_id,
        data
    )

    return success(
        data=offer,
        message="Offer created successfully.",
        status=201
    )


@offer_bp.get("/customers/<int:customer_id>/offers")
def get_customer_offers(customer_id):
    """
    Get all offers for a customer.
    """
    locked_param = request.args.get("locked")
    locked = None
    if locked_param is not None:
        locked = locked_param.lower() in ["true", "1", "yes"]

    offers = offer_service.get_customer_offers(customer_id, locked)

    return success(data=offers)


@offer_bp.patch("/offers/<int:offer_id>/status")
def update_offer_status(offer_id):
    """
    Update an offer's status.
    """
    data = request.get_json(silent=True) or {}

    offer = offer_service.update_status(
        offer_id,
        data.get("status")
    )

    return success(
        data=offer,
        message="Offer status updated successfully."
    )


@offer_bp.get("/offers/<int:offer_id>/emi")
def calculate_emi(offer_id):
    """
    Calculate EMI for an offer.
    """
    emi = offer_service.calculate_emi(offer_id)

    return success(data=emi)