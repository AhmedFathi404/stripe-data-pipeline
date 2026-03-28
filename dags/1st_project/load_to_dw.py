import json, psycopg2

conn = psycopg2.connect("dbname=DataWarehouse user=postgres password=pass host=localhost")
cur = conn.cursor()

# Load customers
with open("data/raw/customers.json") as cus_f:
    customers = json.load(cus_f)
    for c in customers['data']:
        cur.execute("INSERT INTO dim_customers(customer_id, email) VALUES (%s,%s) ON CONFLICT DO NOTHING",
                    (c['id'], c.get('email')))



# Load Payments
# -------------------------------
with open("data/raw/payments.json") as pay_f:
    payments = json.load(pay_f)
    for p in payments['data']:
        cur.execute("""
            INSERT INTO fact_payments(payment_id, customer_id, amount, payment_date)
            VALUES (%s,%s,%s,to_timestamp(%s))
            ON CONFLICT (payment_id) DO NOTHING
        """, (
            p['id'],
            p.get('customer'),
            p.get('amount', 0),
            p.get('created')
        ))

# Load invoices
with open("data/raw/invoices.json") as inv_f:
    invoices = json.load(inv_f)
    for inv in invoices['data']:
        cur.execute("""
            INSERT INTO fact_invoices(invoice_id, customer_id, amount, invoice_date)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (invoice_id) DO NOTHING
        """, (inv['id'], inv['customer'], inv['amount_due'], inv['created']))
conn.commit()
cur.close()
conn.close()