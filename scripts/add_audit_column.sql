ALTER TABLE taxi_trip_data
ADD COLUMN requires_audit BOOLEAN DEFAULT FALSE;

UPDATE taxi_trip_data
SET requires_audit = TRUE
WHERE payment_type = 2;
