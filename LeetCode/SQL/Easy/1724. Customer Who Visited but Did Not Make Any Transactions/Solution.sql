# Write your MySQL query statement below
select customer_id, count(customer_id) as count_no_trans from Visits where visit_id not in
(select t.visit_id 
from Transactions t join Visits v on t.visit_id = v.visit_id group by visit_id)
group by customer_id