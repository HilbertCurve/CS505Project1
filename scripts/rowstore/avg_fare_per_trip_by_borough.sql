SELECT z.borough,
    AVG(t.fare_amount) AS avg_fare
FROM taxi_trip_data t
JOIN taxi_zone_geo z
    ON t.pickup_location_id = z.zone_id
GROUP BY z.borough
ORDER BY avg_fare DESC;
