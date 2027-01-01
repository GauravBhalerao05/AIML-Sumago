-- Database
CREATE DATABASE IF NOT EXISTS company2_db;
USE company2_db;
-- Table Creations
CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
);
CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    department_id INT,
    salary DECIMAL(10,2),
    city VARCHAR(50),
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    category VARCHAR(50),
    price DECIMAL(10,2),
    stock INT
);
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(50)
);
CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    product_id INT,
    customer_id INT,
    quantity INT,
    total_amount DECIMAL(10,2),
    sale_date DATE,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
-- Inserting values inside tables
INSERT INTO departments (department_id, department_name)
VALUES
(1, 'Computer'),
(2, 'Mechanical'),
(3, 'Civil'),
(4, 'Electronics'),
(5, 'Electrical');
INSERT INTO employees (emp_id, emp_name, department_id, salary, city)
VALUES
(101, 'Rahul', 1, 45000.00, 'Nashik'),
(102, 'Priya', 2, 38000.00, 'Pune'),
(103, 'Amit', 1, 52000.00, 'Mumbai'),
(104, 'Sneha', 3, 42000.00, 'Nashik'),
(105, 'Rohan', 4, 35000.00, 'Pune'),
(106, 'Neha', 5, 48000.00, 'Mumbai'),
(107, 'Karan', 2, 40000.00, 'Nashik'),
(108, 'Pooja', 1, 60000.00, 'Pune'),
(109, 'Vikas', 4, 37000.00, 'Mumbai'),
(110, 'Anjali', 3, 55000.00, 'Pune');
INSERT INTO products (product_id, product_name, category, price, stock)
VALUES
(201, 'Laptop', 'Electronics', 55000.00, 10),
(202, 'Mouse', 'Accessories', 500.00, 50),
(203, 'Keyboard', 'Accessories', 1200.00, 30),
(204, 'Mobile', 'Electronics', 25000.00, 15),
(205, 'Chair', 'Furniture', 3500.00, 20),
(206, 'Table', 'Furniture', 6000.00, 12),
(207, 'Headphones', 'Electronics', 2000.00, 25),
(208, 'USB Cable', 'Accessories', 300.00, 100),
(209, 'Monitor', 'Electronics', 12000.00, 8),
(210, 'Desk Lamp', 'Furniture', 1500.00, 40);
INSERT INTO customers (customer_id, customer_name, city)
VALUES
(301, 'Aarav', 'Nashik'),
(302, 'Isha', 'Pune'),
(303, 'Om', 'Mumbai'),
(304, 'Diya', 'Nashik'),
(305, 'Arjun', 'Delhi'),
(306, 'Riya', 'Pune'),
(307, 'Sahil', 'Mumbai'),
(308, 'Meera', 'Delhi'),
(309, 'Aditya', 'Nashik'),
(310, 'Kavya', 'Pune');
INSERT INTO sales (sale_id, product_id, customer_id, quantity, total_amount, sale_date)
VALUES
(401, 201, 301, 1, 55000.00, '2026-12-01'),
(402, 202, 302, 2, 1000.00, '2026-12-02'),
(403, 203, 303, 1, 1200.00, '2026-12-03'),
(404, 204, 304, 1, 25000.00, '2026-12-04'),
(405, 205, 305, 2, 7000.00, '2026-12-05'),
(406, 206, 306, 1, 6000.00, '2026-12-06'),
(407, 207, 307, 3, 6000.00, '2026-12-07'),
(408, 208, 308, 5, 1500.00, '2026-12-08'),
(409, 209, 309, 1, 12000.00, '2026-12-09'),
(410, 210, 310, 2, 3000.00, '2026-12-10'),
(411, 201, 302, 2, 110000.00, '2026-12-11'),
(412, 204, 303, 1, 25000.00, '2026-12-12'),
(413, 202, 305, 4, 2000.00, '2026-12-13'),
(414, 207, 301, 2, 4000.00, '2026-12-14'),
(415, 209, 306, 2, 24000.00, '2026-12-15');
SELECT * FROM departments;

SELECT * FROM employees;

SELECT * FROM products;

SELECT * FROM customers;

SELECT * FROM sales;
-- A. Aggregate Functions
-- 1. Find the total salary of all employees. (4 marks)
select sum(salary) as total_salary from employees;
-- 2. Find the average salary of employees. (4 marks)
select avg(salary) as avg_salary from employees;
-- 3. Count the total number of employees. (4 marks)
select count(emp_id) as total_employees from employees;
-- 4. Find the highest and lowest product prices. (4 marks)
SELECT MAX(price) AS highest_price, MIN(price) AS lowest_price FROM products;
-- 5. Calculate the total sales amount. (4 marks)
select sum(total_amount) as total_sales_amount from sales;
-- B. GROUP BY | 20 Marks
-- 6. Display the total salary of employees in each department. (4 marks)
SELECT d.department_name, SUM(e.salary) AS total_salary
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
GROUP BY d.department_id, d.department_name;
-- 7. Find the average salary of each department. (4 marks)
SELECT d.department_name, AVG(e.salary) AS average_salary
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
GROUP BY d.department_id, d.department_name;
-- 8. Count the number of employees in each city. (4 marks)
select city, count(emp_id) as total_employee from employees group by city;
-- 9. Count the number of products in each category. (4 marks)
select category, count(product_name) as total_products from products group by category;
-- 10. Find the total sales amount for each customer. (4 marks)
SELECT c.customer_name, SUM(s.total_amount) AS total_sales
FROM customers c
INNER JOIN sales s ON c.customer_id = s.customer_id
GROUP BY c.customer_id, c.customer_name;
-- C. HAVING | 20 Marks
-- 11. Display departments having more than 2 employees. (4 marks)
SELECT d.department_name, COUNT(e.emp_id) AS total_employees
FROM departments d
INNER JOIN employees e ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
HAVING COUNT(e.emp_id) > 2;
-- 12. Display departments having an average salary greater than Rs. 25,000. (4 marks)
SELECT d.department_name, AVG(e.salary) AS average_salary
FROM departments d
INNER JOIN employees e ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
HAVING AVG(e.salary) > 25000;
-- 13. Display product categories having more than 3 products. (4 marks)
select category, count(product_name) as total_products from products group by category having count(product_name) > 3;
-- 14. Display cities having more than 2 customers. (4 marks)
select city, count(customer_name) as total_customer from customers group by city having count(customer_name) > 2;
-- 15. Display customers whose total purchase amount exceeds Rs. 5,000. (4 marks)
SELECT customer_name, SUM(total_amount) AS total_purchase FROM customers c
INNER JOIN sales s ON c.customer_id = s.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING SUM(total_amount) > 5000;
-- D. WHERE, HAVING and Aliases | 20 Marks
-- 16. Count employees whose salary is greater than Rs. 20,000. Name the result Total_Employees. (4 marks)
select count(*) as Total_Employees from employees where salary > 20000;
-- 17. Find the average price of Electronics products. Name the result Average_Price. (4 marks)
select avg(price) as Average_Price from products where category = 'Electronics';
-- 18. Display department-wise employee counts for employees earning above Rs. 20,000. Show only departments having at least 2 such employees. (4 marks)
SELECT department_name, COUNT(emp_id) AS Total_Employees FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id
WHERE salary > 20000
GROUP BY d.department_id, d.department_name
HAVING COUNT(emp_id) >= 2;
-- 19. Display category-wise average prices for products priced above Rs. 500. Show categories having an average price above Rs. 1,000. (4 marks)
select category, avg(price) as Average_Price from products where price > 500 group by category having avg(price) > 1000;
-- 20. Calculate customer-wise total sales for transactions above Rs. 500. Display customers having total sales above Rs. 2,000. (4 marks)
SELECT customer_name, SUM(total_amount) AS Total_Sales FROM sales s
INNER JOIN customers c
ON s.customer_id = c.customer_id
WHERE total_amount > 500
GROUP BY c.customer_id, c.customer_name
HAVING SUM(total_amount) > 2000;
-- E. Practical Business Reports | 20 Marks
-- 21. Generate a department-wise report showing total employees, total salary and average salary. (4 marks)
SELECT
    d.department_name,
    COUNT(e.emp_id) AS total_employees,
    SUM(e.salary) AS total_salary,
    AVG(e.salary) AS average_salary
FROM departments d
INNER JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name;
-- 22. Generate a category-wise product report showing minimum, maximum and average price. (4 marks)
SELECT
    category,
    MIN(price) AS minimum_price,
    MAX(price) AS maximum_price,
    AVG(price) AS average_price
FROM products
GROUP BY category;
-- 23. Generate a customer-wise sales report showing total quantity purchased and total purchase amount. (4 marks)
SELECT
    c.customer_name,
    SUM(s.quantity) AS total_quantity,
    SUM(s.total_amount) AS total_purchase_amount
FROM customers c
INNER JOIN sales s
ON c.customer_id = s.customer_id
GROUP BY c.customer_id, c.customer_name;
-- 24. Group employees into High Salary (Rs. 30,000 or above) and Low Salary (below Rs. 30,000). Count employees in each group. (4 marks)
SELECT
    CASE
        WHEN salary >= 30000 THEN 'High Salary'
        ELSE 'Low Salary'
    END AS salary_category,
    COUNT(*) AS total_employees
FROM employees
GROUP BY
    CASE
        WHEN salary >= 30000 THEN 'High Salary'
        ELSE 'Low Salary'
    END;
-- 25. Generate a product-wise sales report showing total quantity sold and total revenue. Display only products with revenue above Rs. 5,000. (4 marks)
SELECT
    p.product_id,
    p.product_name,
    SUM(s.quantity) AS total_quantity_sold,
    SUM(s.total_amount) AS total_revenue
FROM products p
INNER JOIN sales s
ON p.product_id = s.product_id
GROUP BY p.product_id, p.product_name
HAVING SUM(s.total_amount) > 5000;
