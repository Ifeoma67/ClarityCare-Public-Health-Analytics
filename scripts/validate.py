import sys
import pandas as pd

d = pd.read_csv(sys.argv[1])
print("Shape:", d.shape)
print("Missing cells:", d.isna().sum().sum())
print("Duplicate rows:", d.duplicated().sum())
print("Duplicate keys:", d.duplicated(["country", "year", "sex", "age"]).sum())
print("Countries:", d.country.nunique(), "Years:", d.year.min(), d.year.max())
print("Recorded deaths:", d.suicides_no.sum())
g = d.groupby("sex")[["suicides_no", "population"]].sum()
g["crude_rate"] = g.suicides_no / g.population * 100000
print(g)
print(d.groupby("year").country.nunique())
print(d.groupby(["country", "year"]).size().value_counts())
print("Maximum rate rounding difference:", (d["suicides/100k pop"] - d.suicides_no / d.population * 100000).abs().max())
