ALTER TABLE taxi_trip_data_row
ADD COLUMN requires_audit BOOLEAN DEFAULT FALSE;

UPDATE taxi_trip_data_row
SET requires_audit = TRUE
WHERE payment_type = 2;

DROP TABLE taxi_trip_data;
CREATE TABLE taxi_trip_data USING columnar AS SELECT * FROM taxi_trip_data_row;
