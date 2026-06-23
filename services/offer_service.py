from models.offer import Offer

from repositories.offer_repository import OfferRepository
from repositories.customer_repository import CustomerRepository

from services.emi_service import EMIService

from validators.validators import Validator

from utils.constants import (
    PENDING,
    ACTIVE,
    ALLOWED_STATUS_TRANSITIONS,
)

from utils.exceptions import (
    NotFoundException,
    BusinessException
)


class OfferService:

    @staticmethod
    def create_offer(customer_id, data):

        Validator.validate_id(customer_id)

        Validator.required(
            data,
            [
                "lender",
                "amount",
                "interest_rate",
                "tenure_months"
            ]
        )

        Validator.validate_amount(data["amount"])
        Validator.validate_interest_rate(data["interest_rate"])
        Validator.validate_tenure(data["tenure_months"])

        customer = CustomerRepository.get_by_id(customer_id)

        if not customer:
            raise NotFoundException(
                "Customer not found."
            )

        offer = Offer(
            customer_id=customer_id,
            lender=data["lender"],
            amount=data["amount"],
            interest_rate=data["interest_rate"],
            tenure_months=data["tenure_months"],
            min_score_required=data.get(
                "min_score_required",
                650
            ),
            status=PENDING
        )

        offer = OfferRepository.create(offer)

        return offer.to_dict()

    @staticmethod
    def get_customer_offers(customer_id, locked=None):

        Validator.validate_id(customer_id)

        customer = CustomerRepository.get_by_id(customer_id)

        if not customer:
            raise NotFoundException(
                "Customer not found."
            )

        customer_score = customer.cibil_score or 0

        offers = OfferRepository.get_by_customer(customer_id)

        response = []

        for offer in offers:

            offer_data = offer.to_dict()

            is_locked = (
                customer_score < offer.min_score_required
            )

            if locked is not None and locked != is_locked:
                continue

            offer_data["locked"] = is_locked

            offer_data["score_gap"] = max(
                offer.min_score_required - customer_score,
                0
            )

            response.append(offer_data)

        return response

    @staticmethod
    def update_status(offer_id, new_status):

        Validator.validate_id(offer_id)
        Validator.validate_offer_status(new_status)

        offer = OfferRepository.get_by_id(offer_id)

        if not offer:
            raise NotFoundException(
                "Offer not found."
            )

        current_status = offer.status

        if new_status not in ALLOWED_STATUS_TRANSITIONS[current_status]:
            raise BusinessException(
                f"Invalid status transition: "
                f"{current_status} -> {new_status}"
            )

        if new_status == ACTIVE:

            customer = CustomerRepository.get_by_id(
                offer.customer_id
            )

            customer_score = customer.cibil_score or 0

            if customer_score < offer.min_score_required:

                raise BusinessException(
                    "Offer is locked because customer's credit score "
                    "is below the minimum required score."
                )

        offer.status = new_status

        OfferRepository.update()

        return offer.to_dict()

    @staticmethod
    def calculate_emi(offer_id):

        Validator.validate_id(offer_id)

        offer = OfferRepository.get_by_id(offer_id)

        if not offer:
            raise NotFoundException(
                "Offer not found."
            )

        emi = EMIService.calculate(
            principal=offer.amount,
            annual_interest_rate=offer.interest_rate,
            tenure_months=offer.tenure_months
        )

        return {
            "offer_id": offer.id,
            "principal": offer.amount,
            "interest_rate": offer.interest_rate,
            "tenure_months": offer.tenure_months,
            "monthly_emi": emi
        }