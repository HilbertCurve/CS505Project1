from io import StringIO
import os
import subprocess
import sys

import pandas as pd

timer = ["/usr/bin/time", "-f", "%E", "--"]
sql_params = ["psql", "-p", "9700", "-U", "ben", "-d", "ben", "--csv"]

cleanups = {"add_audit_column": "remove_audit"}

def run_sql(name, out=False):
    params = timer + sql_params + ["--file="+name]
    sp = subprocess.run(params, capture_output=True, text=True)
    if (out):
        print("```")
        print(sp.stdout)
        print(sp.stderr)
        print("```")
    return sp

def run_suite(suite_name, path, scripts, index=None):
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
        else:
            print("\twithout index")
        for i in range(5):
            print("Trial " + str(i+1) + ":")
            if index is not None:
                run_sql("./scripts/index_"+index+".sql", out=True)
                print("\tCreated index.")
            sp = run_sql("./scripts/" + path + "/" + s)
            print("\tFinished test.")
            if index is not None:
                run_sql("./scripts/drop_indices.sql", out=True)
                print("\tDropped index.")

            trial_name.append(name)
            trial_num.append(i)
            result.append(pd.read_csv(StringIO(sp.stdout)))
            elapsed.append(sp.stderr.strip())
            print("\tTrial " + str(i+1) + " completed.")
            if name in cleanups:
                sp = run_sql("./cleanups/"+path+"/"+cleanups[name]+".sql", out=True)
                print("\tCleaned up trial " + str(i+1) + ".")
            print("\n")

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
"""
run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables.sql", out=True)
scripts = os.listdir('./scripts/rowstore')
run_suite("row_hash_index", "rowstore", scripts, index="hash")

"""

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql", out=True)
scripts = os.listdir('./scripts/columnstore')
run_suite("col_no_index", "columnstore", scripts)

run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql", out=True)
scripts = os.listdir('./scripts/columnstore')
#scripts=["scale_fare_in_year.sql"]
run_suite("tmp", "columnstore", scripts, index="btree")

# TODO: do this later!!!
"""
run_sql("./scripts/drop_tables.sql", out=True)
run_sql("./scripts/create_tables_columnar.sql", out=True)
scripts = os.listdir('./scripts/columnstore')
run_suite("col_hash_index", "columnstore", scripts, index="hash")
"""
