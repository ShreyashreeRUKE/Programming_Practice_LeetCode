# Write your MySQL query statement below
select e.name as name 
    from employee e 
    join employee m on m.managerId = e.id
group by e.managerId, e.name having count(*) >= 5