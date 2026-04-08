import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
print(df.head())


depression = df[(df["depression_pct"]>=5) and (df["region"]=="Europe")]
depression.sort("depression_pct")
print(depression["country", "depression_pct"])


