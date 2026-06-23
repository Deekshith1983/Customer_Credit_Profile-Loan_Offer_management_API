# Postman Testing Guide

This guide provides a step-by-step sequence to test the entire Credit API backend. Follow the sequence to test both success and failure scenarios for every endpoint.

## 1. Create Customer (Success)

* **Endpoint URL**: `http://localhost:5000/customers`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "name": "John Doe",
      "mobile": "9876543210",
      "pan": "ABCDE1234F"
  }
  ```
* **Success Response**: HTTP 201 Created

## 2. Duplicate Customer (Failure)

* **Endpoint URL**: `http://localhost:5000/customers`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "name": "Jane Doe",
      "mobile": "9876543210",
      "pan": "XYZZZ9876G"
  }
  ```
* **Failure Response**: HTTP 409 Conflict

## 3. Update Credit Score (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/credit-score`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "cibil_score": 600
  }
  ```
* **Success Response**: HTTP 200 OK

## 4. Update Credit Score Invalid ID (Failure)

* **Endpoint URL**: `http://localhost:5000/customers/999/credit-score`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "cibil_score": 750
  }
  ```
* **Failure Response**: HTTP 404 Not Found

## 5. Add Credit Gap (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/credit-gaps`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "factor": "High Credit Utilization",
      "current_value": "80%",
      "ideal_value": "30%",
      "impact": "high",
      "estimated_score_gain": 40,
      "action_description": "Pay down existing credit card debt."
  }
  ```
* **Success Response**: HTTP 201 Created

## 6. Add Credit Gap Invalid Impact (Failure)

* **Endpoint URL**: `http://localhost:5000/customers/1/credit-gaps`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "factor": "Late Payments",
      "current_value": "3",
      "ideal_value": "0",
      "impact": "critical",
      "estimated_score_gain": 50,
      "action_description": "Pay on time."
  }
  ```
* **Failure Response**: HTTP 400 Bad Request
* **Explanation**: 'critical' is not a valid enum impact (only high, medium, low).

## 7. Resolve Credit Gap (Success)

* **Endpoint URL**: `http://localhost:5000/credit-gaps/1/resolve`
* **HTTP Method**: `PATCH`
* **Headers**: None
* **Success Response**: HTTP 200 OK

## 8. Resolve Credit Gap Already Resolved (Failure)

* **Endpoint URL**: `http://localhost:5000/credit-gaps/1/resolve`
* **HTTP Method**: `PATCH`
* **Headers**: None
* **Failure Response**: HTTP 422 Unprocessable Entity
* **Explanation**: The gap was already resolved in the previous step.

## 9. Create Offer (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/offers`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "lender": "Bank XYZ",
      "amount": 500000,
      "interest_rate": 10.5,
      "tenure_months": 36,
      "min_score_required": 650
  }
  ```
* **Success Response**: HTTP 201 Created

## 10. Create Offer Invalid Amount (Failure)

* **Endpoint URL**: `http://localhost:5000/customers/1/offers`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "lender": "Bank ABC",
      "amount": -5000,
      "interest_rate": 10.5,
      "tenure_months": 36,
      "min_score_required": 650
  }
  ```
* **Failure Response**: HTTP 400 Bad Request
* **Explanation**: Amount must be strictly greater than zero.

## 11. List Offers (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/offers`
* **HTTP Method**: `GET`
* **Headers**: None
* **Success Response**: HTTP 200 OK

## 12. List Offers Invalid Customer (Failure)

* **Endpoint URL**: `http://localhost:5000/customers/999/offers`
* **HTTP Method**: `GET`
* **Headers**: None
* **Failure Response**: HTTP 404 Not Found

## 13. Verify Locked Offers (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/offers?locked=true`
* **HTTP Method**: `GET`
* **Headers**: None
* **Success Response**: HTTP 200 OK

## 14. Activate Locked Offer (Failure)

* **Endpoint URL**: `http://localhost:5000/offers/1/status`
* **HTTP Method**: `PATCH`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "status": "active"
  }
  ```
* **Failure Response**: HTTP 422 Unprocessable Entity
* **Expected Output**:
  ```json
  {
      "code": "BUSINESS_RULE_VIOLATION",
      "error": "Offer is locked because customer's credit score is below the minimum required score."
  }
  ```

## 15. Increase Credit Score (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/credit-score`
* **HTTP Method**: `POST`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "cibil_score": 700
  }
  ```
* **Success Response**: HTTP 200 OK

## 16. Activate Offer (Success)

* **Endpoint URL**: `http://localhost:5000/offers/1/status`
* **HTTP Method**: `PATCH`
* **Headers**: `Content-Type: application/json`
* **Request Body**:
  ```json
  {
      "status": "active"
  }
  ```
* **Success Response**: HTTP 200 OK

## 17. Calculate EMI (Success)

* **Endpoint URL**: `http://localhost:5000/offers/1/emi`
* **HTTP Method**: `GET`
* **Headers**: None
* **Success Response**: HTTP 200 OK
* **Expected Output**:
  ```json
  {
      "interest_rate": 10.5,
      "monthly_emi": 16251.22,
      "offer_id": 1,
      "principal": 500000.0,
      "tenure_months": 36
  }
  ```

## 18. Calculate EMI Invalid Offer (Failure)

* **Endpoint URL**: `http://localhost:5000/offers/999/emi`
* **HTTP Method**: `GET`
* **Headers**: None
* **Failure Response**: HTTP 404 Not Found

## 19. Improvement Summary (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/improvement-summary`
* **HTTP Method**: `GET`
* **Headers**: None
* **Success Response**: HTTP 200 OK

## 20. Improvement Summary Invalid Customer (Failure)

* **Endpoint URL**: `http://localhost:5000/customers/999/improvement-summary`
* **HTTP Method**: `GET`
* **Headers**: None
* **Failure Response**: HTTP 404 Not Found

## 21. Get Credit Profile (Success)

* **Endpoint URL**: `http://localhost:5000/customers/1/credit-profile`
* **HTTP Method**: `GET`
* **Headers**: None
* **Success Response**: HTTP 200 OK

## 22. Get Credit Profile Invalid Customer (Failure)

* **Endpoint URL**: `http://localhost:5000/customers/999/credit-profile`
* **HTTP Method**: `GET`
* **Headers**: None
* **Failure Response**: HTTP 404 Not Found
