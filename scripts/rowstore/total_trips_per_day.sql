SELECT DATE(pickup_datetime) AS trip_date,
    COUNT(*) AS total_trips
FROM taxi_trip_data
GROUP BY trip_date
ORDER BY trip_date;
