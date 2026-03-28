import psycopg2

conn = psycopg2.connect("dbname=DataWarehouse user=postgres password=pass host=localhost")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS customers_summary AS
SELECT
    c.customer_id,
    c.email,
    COUNT(p.payment_id) AS total_transactions,
    COALESCE(SUM(p.amount),0) AS total_spent,
    COALESCE(AVG(p.amount),0) AS average_spent,
    COALESCE(SUM(i.amount),0) AS total_invoiced,
    MAX(p.payment_date) AS last_payment_date
FROM dim_customers c
LEFT JOIN fact_payments p ON c.customer_id = p.customer_id
LEFT JOIN fact_invoices i ON c.customer_id = i.customer_id
GROUP BY c.customer_id, c.email;
""")

conn.commit()
cur.close()
conn.close()