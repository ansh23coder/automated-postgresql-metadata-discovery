-- 02_schema_change_demo.sql
-- Run AFTER baseline discovery. Then run discovery again to see schema drift.
ALTER TABLE sales.customers ADD COLUMN loyalty_tier VARCHAR(20) DEFAULT 'STANDARD';
ALTER TABLE sales.orders ALTER COLUMN shipping_city TYPE VARCHAR(120);
CREATE INDEX IF NOT EXISTS idx_customers_status ON sales.customers(customer_status);
