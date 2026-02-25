CREATE TABLE taxi_trip_data (
    vendor_id INTEGER,
    pickup_datetime TIMESTAMP,
    dropoff_datetime TIMESTAMP,
    passenger_count INTEGER,
    trip_distance FLOAT,
    rate_code INTEGER,
    store_and_fwd_flag CHAR,
    payment_type INTEGER,
    fare_amount DEC(10,2),
    extra DEC(10,2),
    mta_tax DEC(10,2),
    tip_amount DEC(10,2),
    tolls_amount DEC(10,2),
    imp_surcharge DEC(10,2),
    total_amount DEC(10,2),
    pickup_location_id INTEGER,
    dropoff_location_id INTEGER
)
USING columnar;
\copy taxi_trip_data from 'taxi_trip_data.csv' csv header;
CREATE TABLE taxi_trip_data_row AS SELECT * FROM taxi_trip_data;
/*
COPY taxi_trip_data(vendor_id, pickup_datetime, dropoff_datetime,
    passenger_count, trip_distance, rate_code, store_and_fwd_flag,
    payment_type, fare_amount, extra, mta_tax, tip_amount, tolls_amount,
    imp_surcharge, total_amount, pickup_location_id, dropoff_location_id)
FROM './taxi_trip_data.csv' DELIMITER ',' CSV HEADER;
*/

CREATE TABLE taxi_zone_geo (
    zone_id INTEGER,
    zone_name VARCHAR(128),
    borough VARCHAR(64)
)
USING columnar;
\copy taxi_zone_geo from 'taxi_zone_geo.csv' csv header;
CREATE TABLE taxi_zone_geo_row AS SELECT * FROM taxi_zone_geo;
/*
COPY taxi_zone_geo(zone_id,zone_name,borough,zone_geom)
FROM './taxi_zone_geo.csv' DELIMITER ',' CSV HEADER;
*/
