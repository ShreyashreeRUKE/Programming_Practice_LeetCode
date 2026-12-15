# Write your MySQL query statement below
select class 
from (select *,count(class) as c from Courses group by class having c >= 5) as cnn