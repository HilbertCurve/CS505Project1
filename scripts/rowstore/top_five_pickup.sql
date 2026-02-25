SELECT z.zone_name,
    COUNT(*) AS trip_count
FROM taxi_trip_data t
JOIN taxi_zone_geo z
    ON t.pickup_location_id = z.zone_id
GROUP BY z.zone_name
ORDER BY trip_count DESC
LIMIT 5;
