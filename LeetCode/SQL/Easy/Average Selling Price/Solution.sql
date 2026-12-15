# Write your MySQL query statement below
#select p.product_id, avg() from
#select * 
#from Prices p join UnitsSold u on p.product_id = u.product_id 
#group by product_id


select p.product_id, 
case when 
    u.units > 1 
    then round(sum(p.price * u.units)/sum(units),2) 
    else 0 end
    as average_price
from Prices p left join UnitsSold u 
on p.product_id = u.product_id 
where u.purchase_date between p.start_date and p.end_date
group by p.product_id
