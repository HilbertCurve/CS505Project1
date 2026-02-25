UPDATE taxi_trip_data_row
SET fare_amount = fare_amount*1.05
WHERE EXTRACT(YEAR FROM pickup_datetime) = 2018;

DROP TABLE taxi_trip_data;
CREATE TABLE taxi_trip_data USING columnar AS SELECT * FROM taxi_trip_data_row;

