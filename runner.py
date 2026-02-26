from io import StringIO
import os
import subprocess
import sys

import pandas as pd

timer = ["/usr/bin/time", "-f", "%E", "--"]
sql_params = ["psql", "-p", "9700", "-U", "ben", "-d", "ben", "--csv"]

cleanups = {"add_audit_column": "remove_audit"}
indexes = {""}

def run_sql(name, out=False):
    params = timer + sql_params + ["--file="+name]
    sp = subprocess.run(params, capture_output=True, text=True)
    if (out):
        print("```")
        print(sp.stdout)
        print(sp.stderr)
        print("```")
    return sp
indexes = {"scale_fare_in_year": "pickup_datetime",
           "total_revenue": "total_amount",
           "total_trips_per_day": "pickup_datetime",
           "update_trip_dropoff": "pickup_datetime",
           "update_trip_fare": "pickup_datetime"}

def run_self_index(column, kind="hash", out=False):
    if column in indexes:
        cmd = F"CREATE INDEX {kind}_idx ON taxi_trip_data USING {kind} ({indexes[column]})"
        print("\tCOMMAND: " + cmd)
        params = timer + sql_params + ["-c", cmd]
        sp = subprocess.run(params, capture_output=True, text=True)
        if (out):
            print("```")
            print(sp.stdout)
            print(sp.stderr)
            print("```")
        return sp
    return None

def run_suite(suite_name, path, scripts, index=None, self_index=False):
    result = []
    trial_name = []
    trial_num = []
    elapsed = []

    for s in scripts:
        name = os.path.splitext(s)[0]
        print("Running " + s)
        if name in cleanups:
            print("\twith cleanup " + cleanups[name]+".sql")
        if index is not None:
            print("\twith index " + index)
            run_sql("./scripts/index_"+index+".sql", out=True)
            print("\tCreated index.")
        elif self_index:
            print("\twith self index")
            run_self_index(name, out=True)
            print("\tCreated custom index.")
        else:
            print("\twithout index")

        for i in range(5):
            print("Trial " + str(i+1) + ":")
            sp = run_sql("./scripts/" + path + "/" + s)
            print("\tFinished test.")

            trial_name.append(name)
            trial_num.append(i)
            result.append(pd.read_csv(StringIO(sp.stdout)))
            elapsed.append(sp.stderr.strip())
            print("\tTrial " + str(i+1) + " completed.")
            if name in cleanups:
                sp = run_sql("./cleanups/"+path+"/"+cleanups[name]+".sql", out=True)
                print("\tCleaned up trial " + str(i+1) + ".")
            print("\n")

        if index is not None or self_index:
            run_sql("./scripts/drop_indices.sql", out=True)
            print("\tDropped index.")

    print("Finished " + str(5) + " trials of " + str(len(scripts)) + " test cases.")

    trial_table = pd.DataFrame({
        "trial_name": trial_name,
        "trial_num": trial_num,
        "elapsed": elapsed})

    trial_table.to_csv("./out/" + suite_name + ".csv", index=False)

"""
run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/format_test/create_tables_native.sql")
scripts = os.listdir("./scripts/format_test/rowstore")
run_suite("row_native", "format_test/rowstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables.sql")
scripts = os.listdir("./scripts/format_test/rowstore")
run_suite("row_db_impl", "format_test/rowstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/format_test/create_tables_columnar_native.sql")
scripts = os.listdir("./scripts/format_test/columnstore")
run_suite("col_native", "format_test/columnstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql")
scripts = os.listdir("./scripts/format_test/columnstore")
run_suite("col_db_impl", "format_test/columnstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables.sql", out=True)
scripts = os.listdir('./scripts/rowstore')
run_suite("row_no_index", "rowstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables.sql", out=True)
scripts = os.listdir('./scripts/rowstore')
run_suite("row_btree_index", "rowstore", scripts, index="btree")
"""
# TODO: do this later!!!
run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables.sql", out=True)
scripts = os.listdir('./scripts/rowstore')
run_suite("row_hash_index", "rowstore", scripts, self_index=True)

"""
run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql", out=True)
scripts = os.listdir('./scripts/columnstore')
run_suite("col_no_index", "columnstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql", out=True)
scripts = os.listdir('./scripts/columnstore')
run_suite("col_btree_index", "columnstore", scripts, index="btree")

"""

# TODO: do this later!!!
run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql", out=True)
scripts = os.listdir('./scripts/columnstore')
run_suite("col_hash_index", "columnstore", scripts, self_index=True)
