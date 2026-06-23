# Credit API

A production-ready REST API backend built with Python, Flask, and SQLite.

## Overview

This project provides a complete backend for managing customers, their credit gaps, and financial offers. The application is built using a clean architecture pattern with a clear separation of concerns between routes, services, and repositories.

## Features

- **Customers**: Create and manage customer profiles, including tracking their CIBIL score.
- **Credit Gaps**: Record credit improvement actions, estimate score gains, and track resolution.
- **Offers**: Generate and manage financial offers, calculate EMIs, and track offer status transitions based on credit scores.
- **Summary & Profiles**: Retrieve comprehensive credit profiles and improvement summaries dynamically.
- **Architecture**: Application factory pattern, Flask blueprints, SQLAlchemy ORM.
- **Error Handling**: Centralized exception management providing consistent JSON error formats.
- **Validation**: Strict input validation using centralized validators.

## Folder Structure

```text
credit-api/
│
├── app.py                      # Application entry point
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── .env.example                # Example environment file
├── README.md                   # Project documentation
│
├── database/
│   ├── db.py                   # SQLAlchemy instance
│   └── schema.sql              # Raw database schema
│
├── models/
│   ├── customer.py             # Customer model
│   ├── credit_gap.py           # Credit Gap model
│   └── offer.py                # Offer model
│
├── repositories/
│   ├── customer_repository.py  # Customer DB operations
│   ├── credit_gap_repository.py# Credit Gap DB operations
│   └── offer_repository.py     # Offer DB operations
│
├── services/
│   ├── customer_service.py     # Customer business logic
│   ├── credit_gap_service.py   # Credit Gap business logic
│   ├── offer_service.py        # Offer business logic
│   └── emi_service.py          # EMI calculation logic
│
├── routes/
│   ├── customer_routes.py      # Customer API endpoints
│   ├── credit_gap_routes.py    # Credit Gap API endpoints
│   └── offer_routes.py         # Offer API endpoints
│
├── validators/
│   └── validators.py           # Input validation logic
│
├── middleware/
│   └── request_logger.py       # API request logging
│
├── utils/
│   ├── response.py             # Standardized JSON responses
│   ├── exceptions.py           # Custom exception classes
│   ├── helpers.py              # General utility functions
│   └── constants.py            # Shared constants
│
├── postman/
│   └── Credit_API.postman_collection.json # API Postman collection
│
└── docs/
    └── POSTMAN_TESTING_GUIDE.md # Postman testing instructions
```

## Installation

### Prerequisites
- Python 3.8+
- SQLite3

### Virtual Environment Creation

Create a virtual environment to manage dependencies locally:

For Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

For macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Dependency Installation

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file in the root directory. You can copy the provided example:

```bash
cp .env.example .env
```

Ensure the contents look similar to:

```ini
FLASK_APP=app.py
FLASK_ENV=development
FLASK_RUN_HOST=0.0.0.0
FLASK_RUN_PORT=5000
DATABASE_URL=sqlite:///instance/credit.db
SECRET_KEY=your_secure_secret_key
```

### Database Initialization

The application automatically creates the database and the necessary tables when the application starts for the first time. The SQLite database will be created in the `instance/` folder.

### Running the application

Start the Flask development server:

```bash
flask run
# or alternatively
python app.py
```

The API will be accessible at `http://localhost:5000`.

## API Testing using Postman

We have provided a fully configured Postman collection to test the application.

1. Open Postman.
2. Click on **Import**.
3. Select the `postman/Credit_API.postman_collection.json` file.
4. Set the collection variables if needed (e.g., base URL is usually `http://localhost:5000`).
5. Refer to `docs/POSTMAN_TESTING_GUIDE.md` for a comprehensive step-by-step guide on how to run tests simulating the complete user journey, including success and failure scenarios.
