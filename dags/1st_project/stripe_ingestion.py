import stripe, json, os

stripe.api_key = "STRIPE_API_KEY"

# Create folder
os.makedirs("data/raw")

# Get customers
customers = stripe.Customer.list(limit=100)
with open("data/raw/customers.json", "w") as f:
    json.dump(customers, f)

# Get payments
payments = stripe.PaymentIntent.list(limit=100)
with open("data/raw/payments.json", "w") as f:
    json.dump(payments, f)

# Fetch invoices from Stripe
invoices = stripe.Invoice.list(limit=100)
with open("data/raw/invoices.json", "w") as f:
    json.dump(invoices, f)