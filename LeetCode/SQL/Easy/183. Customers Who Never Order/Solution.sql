# Write your MySQL query statement below
select name as Customers from Customers where name not in 
(select c.name
from Customers c join Orders o 
on c.id = o.customerId)