UPDATE taxi_trip_data_row
SET fare_amount = 30.00
WHERE pickup_datetime = '2018-03-29 13:37:13'
    AND dropoff_datetime = '2018-03-29 14:17:01'
    AND pickup_location_id = 161
    AND dropoff_location_id = 1;
-- no id field, picked enough predicates to guarantee uniqueness

DROP TABLE taxi_trip_data;
CREATE TABLE taxi_trip_data USING columnar AS SELECT * FROM taxi_trip_data_row;

