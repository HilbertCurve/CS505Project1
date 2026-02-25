CREATE INDEX hash_idx ON taxi_trip_data USING hash (total_amount, pickup_location_id, dropoff_location_id);
