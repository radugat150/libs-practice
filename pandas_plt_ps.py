import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
print(df.head())


depression = df[(df["depression_pct"]>=5) and (df["region"]=="Europe")]
depression.sort("depression_pct")
print(depression["country", "depression_pct"])


df["suicides total"]=df["suicide_rate_per100k"]*df["population_millions"]*10
print (df["country", "suicides total"])
print (df.nlargest(5, ["suicides total"]))
Ukraine = df[df["country"=="Ukraine"]]
print (Ukraine["suicides total"])


