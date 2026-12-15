# Write your MySQL query statement below
select class 
from (select *,count(class) as c from Courses) as cnn