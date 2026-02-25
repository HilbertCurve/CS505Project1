import os
import sys

import pandas as pd

def convert(ts: str) -> float:
    minute, second = ts.split(':', 2)
    return 60 * float(minute) + float(second)

def aggregate(name):
    df = pd.read_csv(name)
    ret = []
    for i in range(int(df["elapsed"].count() / 5)):
        s = df["elapsed"][5*i:5*i+5].map(convert).sum()
        ret.append(s / 5)

    return ret

for s in os.listdir("./out/"):
    print(s + ":", aggregate("./out/" + s))

