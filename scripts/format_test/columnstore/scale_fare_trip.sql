UPDATE taxi_trip_data_row
SET fare_amount = fare_amount * 1.25,
    trip_distance = trip_distance * 0.90;

DROP TABLE taxi_trip_data;
CREATE TABLE taxi_trip_data USING columnar AS SELECT * FROM taxi_trip_data_row;

