Note: we did not need full geometry data from `taxi_zone_geo.csv`, so I ran the following command to strip the geometry column:
```bash
cat taxi_zone_geo.csv | cut -d , -f 1,2,3 > out.csv
```
I then rename `out.csv` to `taxi_zone_geo.csv`. Thanks to [this post](https://unix.stackexchange.com/questions/417547/remove-specific-columns-from-csv-using-awk)
for the help.

To set up citus, I followed the steps in this tutorial:
`https://docs.citusdata.com/en/stable/installation/single_node_debian.html`
I then gave myself admin permissions and a toy database by running the
following as the `postgres` user:

```sql
CREATE ROLE ben;
ALTER ROLE ben SUPERUSER LOGIN CREATEDB;
CREATE DATABASE ben;
```

