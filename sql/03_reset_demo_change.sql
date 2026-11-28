-- 03_reset_demo_change.sql
-- Optional: restore the original schema after the drift demonstration.
DROP INDEX IF EXISTS sales.idx_customers_status;
ALTER TABLE sales.orders ALTER COLUMN shipping_city TYPE VARCHAR(80);
ALTER TABLE sales.customers DROP COLUMN IF EXISTS loyalty_tier;
