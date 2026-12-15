# Write your MySQL query statement below
select Person.firstname, person.lastname, address.city, address.state from person left join address on person.personid = address.personid;