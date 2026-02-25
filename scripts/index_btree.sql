CREATE INDEX btree_idx ON taxi_trip_data USING btree (total_amount, pickup_location_id, dropoff_location_id);
