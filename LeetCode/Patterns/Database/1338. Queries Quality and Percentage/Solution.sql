# Write your MySQL query statement below
#select distinct query_name, quality, poor_query_percentage from 
(select distinct query_name, 
round(avg(rating/position),2) as quality,
(count(case when rating < 3 then 1 end)/count(query_name))*100 as poor_query_percentage from Queries group by query_name)