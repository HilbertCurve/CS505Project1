Note: we did not need full geometry data from `taxi_zone_geo.csv`, so I ran the following command to strip the geometry column:
```bash
cat taxi_zone_geo.csv | cut -d , -f 1,2,3 > out.csv
```
Thanks to [this post](https://unix.stackexchange.com/questions/417547/remove-specific-columns-from-csv-using-awk)
for the help.
