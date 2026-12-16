# Write your MySQL query statement below
select machine_id, 
round(avg(t),3) as processing_time 
from
    (select *,
    (sum(case when activity_type = "end" then timestamp end) - 
    sum(case when activity_type = "start" then timestamp end)) as t 
    from Activity 
    group by machine_id, process_id) as a
group by machine_id