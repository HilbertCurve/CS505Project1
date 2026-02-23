from io import StringIO
import os
import subprocess
import sys

import pandas as pd

timer = ["/usr/bin/time", "-f", "%E", "--"]
sql_params = ["psql", "-p", "9700", "-U", "ben", "-d", "ben", "--csv"]
scripts = []
if len(sys.argv) == 1:
    scripts = os.listdir('./scripts')
else:
    scripts = sys.argv[1:]

cleanups = {"add_audit_column": "remove_audit"}

result = []
trial_name = []
trial_num = []
elapsed = []

for s in scripts:
    name = os.path.splitext(s)[0]
    print("Running " + s)
    if name in cleanups:
        print("\twith cleanup " + cleanups[name]+".sql")
    for i in range(5):
        params = timer + sql_params + ["--file=./scripts/"+s]

        sp = subprocess.run(params, capture_output=True, text=True)

        trial_name.append(name)
        trial_num.append(i)
        result.append(pd.read_csv(StringIO(sp.stdout)))
        elapsed.append(sp.stderr.strip())
        print("Trial " + str(i+1) + " completed.")
        if name in cleanups:
            params = sql_params + ["--file=./cleanups/"+cleanups[name]+".sql"]
            subprocess.run(params, capture_output=True, text=True)
            print("Cleaned up trial " + str(i+1) + ".")

print("Finished " + str(5) + " trials of " + str(len(scripts)) + " test cases.")

trial_table = pd.DataFrame({
    "trial_name": trial_name,
    "trial_num": trial_num,
    "elapsed": elapsed})

trial_table.to_csv("trial_data.csv", index=False)

