UPDATE taxi_trip_data
SET dropoff_location_id = 123
WHERE pickup_datetime = '2018-03-29 13:37:13'
    AND dropoff_datetime = '2018-03-29 14:17:01'
    AND pickup_location_id = 161
    AND dropoff_location_id = 1;

