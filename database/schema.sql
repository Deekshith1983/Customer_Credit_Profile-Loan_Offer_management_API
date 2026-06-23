CREATE TABLE customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    mobile TEXT UNIQUE NOT NULL,
    pan TEXT NOT NULL,
    cibil_score INTEGER,
    score_fetched_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE credit_gaps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    factor TEXT NOT NULL,
    current_value TEXT NOT NULL,
    ideal_value TEXT NOT NULL,
    impact TEXT CHECK(impact IN ('high','medium','low')),
    estimated_score_gain INTEGER NOT NULL,
    action_description TEXT NOT NULL,
    status TEXT DEFAULT 'open'
        CHECK(status IN ('open','resolved')),
    resolved_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(customer_id) REFERENCES customers(id)
);

CREATE TABLE offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    lender TEXT NOT NULL,
    amount REAL NOT NULL,
    interest_rate REAL NOT NULL,
    tenure_months INTEGER NOT NULL,
    min_score_required INTEGER DEFAULT 650,
    status TEXT DEFAULT 'pending'
        CHECK(status IN ('pending','active','disbursed')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(customer_id) REFERENCES customers(id)
);