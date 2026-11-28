-- 01_seed_data.sql
-- Deterministic demo data: 12 customers, 8 products, 18 orders and related rows.
INSERT INTO sales.customers
(customer_id, first_name, last_name, email, phone, city, state, customer_status)
VALUES
(1,'Aarav','Sharma','aarav.sharma@example.com','9876500001','Bhopal','Madhya Pradesh','ACTIVE'),
(2,'Diya','Verma','diya.verma@example.com','9876500002','Indore','Madhya Pradesh','ACTIVE'),
(3,'Kabir','Singh','kabir.singh@example.com','9876500003','Delhi','Delhi','ACTIVE'),
(4,'Anaya','Patel','anaya.patel@example.com','9876500004','Ahmedabad','Gujarat','ACTIVE'),
(5,'Vihaan','Gupta','vihaan.gupta@example.com','9876500005','Jaipur','Rajasthan','INACTIVE'),
(6,'Isha','Mehta','isha.mehta@example.com','9876500006','Mumbai','Maharashtra','ACTIVE'),
(7,'Reyansh','Jain','reyansh.jain@example.com','9876500007','Pune','Maharashtra','ACTIVE'),
(8,'Saanvi','Rao','saanvi.rao@example.com','9876500008','Hyderabad','Telangana','ACTIVE'),
(9,'Advait','Nair','advait.nair@example.com','9876500009','Kochi','Kerala','SUSPENDED'),
(10,'Myra','Das','myra.das@example.com','9876500010','Kolkata','West Bengal','ACTIVE'),
(11,'Arjun','Kapoor','arjun.kapoor@example.com','9876500011','Chandigarh','Chandigarh','ACTIVE'),
(12,'Aadhya','Joshi','aadhya.joshi@example.com','9876500012','Bhopal','Madhya Pradesh','ACTIVE')
ON CONFLICT (customer_id) DO NOTHING;

INSERT INTO sales.products
(product_id, sku, product_name, category, unit_price, is_active)
VALUES
(1,'ELEC-001','Wireless Mouse','Electronics',799.00,TRUE),
(2,'ELEC-002','Mechanical Keyboard','Electronics',2499.00,TRUE),
(3,'ELEC-003','USB-C Hub','Electronics',1599.00,TRUE),
(4,'HOME-001','Desk Lamp','Home',999.00,TRUE),
(5,'HOME-002','Water Bottle','Home',399.00,TRUE),
(6,'BOOK-001','SQL for Data Engineers','Books',649.00,TRUE),
(7,'BOOK-002','Python Automation Guide','Books',549.00,TRUE),
(8,'OFF-001','Notebook Pack','Office',199.00,TRUE)
ON CONFLICT (product_id) DO NOTHING;

INSERT INTO sales.orders
(order_id, customer_id, order_date, order_status, shipping_city, total_amount)
VALUES
(1001,1,'2026-10-01 10:15','DELIVERED','Bhopal',3298.00),
(1002,2,'2026-10-02 11:20','SHIPPED','Indore',1598.00),
(1003,3,'2026-10-03 09:10','DELIVERED','Delhi',2499.00),
(1004,4,'2026-10-04 15:30','PROCESSING','Ahmedabad',1198.00),
(1005,5,'2026-10-05 12:00','CANCELLED','Jaipur',799.00),
(1006,6,'2026-10-06 13:45','DELIVERED','Mumbai',3148.00),
(1007,7,'2026-10-07 16:05','SHIPPED','Pune',1197.00),
(1008,8,'2026-10-08 10:00','DELIVERED','Hyderabad',649.00),
(1009,9,'2026-10-09 17:25','PLACED','Kochi',1599.00),
(1010,10,'2026-10-10 14:40','DELIVERED','Kolkata',1398.00),
(1011,11,'2026-10-11 09:35','PROCESSING','Chandigarh',2998.00),
(1012,12,'2026-10-12 18:10','DELIVERED','Bhopal',998.00),
(1013,1,'2026-10-13 11:10','SHIPPED','Bhopal',1048.00),
(1014,2,'2026-10-14 12:25','DELIVERED','Indore',2499.00),
(1015,3,'2026-10-15 08:50','PLACED','Delhi',1198.00),
(1016,6,'2026-10-16 19:15','DELIVERED','Mumbai',1599.00),
(1017,8,'2026-10-17 10:45','CANCELLED','Hyderabad',399.00),
(1018,10,'2026-10-18 14:15','DELIVERED','Kolkata',1348.00)
ON CONFLICT (order_id) DO NOTHING;

INSERT INTO sales.order_items (order_item_id, order_id, product_id, quantity, unit_price)
VALUES
(1,1001,2,1,2499),(2,1001,8,4,199),
(3,1002,1,2,799),
(4,1003,2,1,2499),
(5,1004,4,1,999),(6,1004,8,1,199),
(7,1005,1,1,799),
(8,1006,3,1,1599),(9,1006,6,1,649),(10,1006,5,2,450),
(11,1007,5,3,399),
(12,1008,6,1,649),
(13,1009,3,1,1599),
(14,1010,4,1,999),(15,1010,5,1,399),
(16,1011,2,1,2499),(17,1011,8,2,199),(18,1011,5,1,101),
(19,1012,4,1,999),
(20,1013,6,1,649),(21,1013,7,1,399),
(22,1014,2,1,2499),
(23,1015,4,1,999),(24,1015,8,1,199),
(25,1016,3,1,1599),
(26,1017,5,1,399),
(27,1018,7,2,549),(28,1018,8,1,250)
ON CONFLICT (order_item_id) DO NOTHING;

INSERT INTO sales.payments
(payment_id, order_id, payment_method, payment_status, amount, paid_at)
VALUES
(1,1001,'UPI','SUCCESS',3298,'2026-10-01 10:20'),
(2,1002,'CARD','SUCCESS',1598,'2026-10-02 11:25'),
(3,1003,'NETBANKING','SUCCESS',2499,'2026-10-03 09:15'),
(4,1004,'UPI','PENDING',1198,NULL),
(5,1005,'CARD','REFUNDED',799,'2026-10-05 12:10'),
(6,1006,'UPI','SUCCESS',3148,'2026-10-06 13:50'),
(7,1007,'COD','PENDING',1197,NULL),
(8,1008,'CARD','SUCCESS',649,'2026-10-08 10:05'),
(9,1009,'UPI','PENDING',1599,NULL),
(10,1010,'CARD','SUCCESS',1398,'2026-10-10 14:45'),
(11,1011,'UPI','PENDING',2998,NULL),
(12,1012,'NETBANKING','SUCCESS',998,'2026-10-12 18:15'),
(13,1013,'UPI','SUCCESS',1048,'2026-10-13 11:15'),
(14,1014,'CARD','SUCCESS',2499,'2026-10-14 12:30'),
(15,1015,'COD','PENDING',1198,NULL),
(16,1016,'UPI','SUCCESS',1599,'2026-10-16 19:20'),
(17,1017,'CARD','FAILED',399,NULL),
(18,1018,'UPI','SUCCESS',1348,'2026-10-18 14:20')
ON CONFLICT (payment_id) DO NOTHING;

INSERT INTO inventory.stock (stock_id, product_id, warehouse_code, available_qty)
VALUES
(1,1,'BPL-01',120),(2,2,'BPL-01',45),(3,3,'IND-01',60),(4,4,'BPL-01',80),
(5,5,'MUM-01',200),(6,6,'DEL-01',150),(7,7,'DEL-01',90),(8,8,'BPL-01',300)
ON CONFLICT (stock_id) DO NOTHING;

INSERT INTO marketing.campaigns
(campaign_id, campaign_name, channel, start_date, end_date, budget)
VALUES
(1,'Festive Electronics Sale','EMAIL','2026-10-01','2026-10-15',50000),
(2,'Home Essentials Week','SOCIAL','2026-10-05','2026-10-12',25000),
(3,'Books for Developers','SEARCH','2026-10-10','2026-10-31',15000)
ON CONFLICT (campaign_id) DO NOTHING;

-- Keep identity sequences aligned after explicit IDs.
SELECT setval(pg_get_serial_sequence('sales.customers','customer_id'), GREATEST((SELECT MAX(customer_id) FROM sales.customers),1));
SELECT setval(pg_get_serial_sequence('sales.products','product_id'), GREATEST((SELECT MAX(product_id) FROM sales.products),1));
SELECT setval(pg_get_serial_sequence('sales.orders','order_id'), GREATEST((SELECT MAX(order_id) FROM sales.orders),1));
SELECT setval(pg_get_serial_sequence('sales.order_items','order_item_id'), GREATEST((SELECT MAX(order_item_id) FROM sales.order_items),1));
SELECT setval(pg_get_serial_sequence('sales.payments','payment_id'), GREATEST((SELECT MAX(payment_id) FROM sales.payments),1));
SELECT setval(pg_get_serial_sequence('inventory.stock','stock_id'), GREATEST((SELECT MAX(stock_id) FROM inventory.stock),1));
SELECT setval(pg_get_serial_sequence('marketing.campaigns','campaign_id'), GREATEST((SELECT MAX(campaign_id) FROM marketing.campaigns),1));
