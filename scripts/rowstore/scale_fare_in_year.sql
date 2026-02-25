UPDATE taxi_trip_data
SET fare_amount = fare_amount*1.05
WHERE EXTRACT(YEAR FROM pickup_datetime) = 2018;
