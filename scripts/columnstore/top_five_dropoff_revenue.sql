SELECT z.zone_name,
    SUM(total_amount) AS total_revenue
FROM taxi_trip_data t
JOIN taxi_zone_geo z
    ON t.dropoff_location_id = z.zone_id
GROUP BY z.zone_name
ORDER BY total_revenue DESC
LIMIT 5;
