import csv
import random
import os
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# -------------------
# CONFIG
# -------------------
NUM_USERS = 5
ACCOUNTS_PER_USER = 2
NUM_TRANSACTIONS = 500

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# Categories with weights (realistic spending)
CATEGORIES = [
    {"id": 1, "name": "Groceries", "weight": 30},
    {"id": 2, "name": "Rent", "weight": 10},
    {"id": 3, "name": "Utilities", "weight": 15},
    {"id": 4, "name": "Entertainment", "weight": 15},
    {"id": 5, "name": "Transportation", "weight": 15},
    {"id": 6, "name": "Salary", "weight": 15},
]

# -------------------
# USERS
# -------------------
users = []
for i in range(1, NUM_USERS + 1):
    users.append({
        "user_id": i,
        "name": fake.name(),
        "email": fake.email()
    })

with open(f"{DATA_DIR}/users.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=users[0].keys())
    writer.writeheader()
    writer.writerows(users)

# -------------------
# ACCOUNTS
# -------------------
accounts = []
account_id = 1

for user in users:
    for _ in range(ACCOUNTS_PER_USER):
        accounts.append({
            "account_id": account_id,
            "user_id": user["user_id"],
            "account_type": random.choice(["Checking", "Savings"]),
            "balance": round(random.uniform(500, 8000), 2)
        })
        account_id += 1

with open(f"{DATA_DIR}/accounts.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=accounts[0].keys())
    writer.writeheader()
    writer.writerows(accounts)

# -------------------
# CATEGORIES
# -------------------
with open(f"{DATA_DIR}/categories.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["category_id", "name"])
    writer.writeheader()
    for cat in CATEGORIES:
        writer.writerow({
            "category_id": cat["id"],
            "name": cat["name"]
        })

# -------------------
# TRANSACTIONS
# -------------------
transactions = []
category_choices = [cat["id"] for cat in CATEGORIES]
category_weights = [cat["weight"] for cat in CATEGORIES]

for i in range(1, NUM_TRANSACTIONS + 1):
    account = random.choice(accounts)
    category_id = random.choices(category_choices, weights=category_weights)[0]
    category_name = next(c["name"] for c in CATEGORIES if c["id"] == category_id)

    date = datetime.now() - timedelta(days=random.randint(0, 120))

    if category_name == "Salary":
        amount = round(random.uniform(1500, 3500), 2)
        description = "Paycheck deposit"
    elif category_name == "Rent":
        amount = round(-random.uniform(900, 1600), 2)
        description = "Monthly rent"
    else:
        amount = round(-random.uniform(5, 250), 2)
        description = fake.sentence(nb_words=3)

    transactions.append({
        "transaction_id": i,
        "account_id": account["account_id"],
        "date": date.strftime("%Y-%m-%d"),
        "amount": amount,
        "category_id": category_id,
        "description": description
    })

with open(f"{DATA_DIR}/transactions.csv", "w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "transaction_id",
            "account_id",
            "date",
            "amount",
            "category_id",
            "description"
        ]
    )
    writer.writeheader()
    writer.writerows(transactions)

print("✔ CSV files generated successfully in /data")
