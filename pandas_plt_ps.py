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


mask=(df["mh_system_score"]<=5) and (df["gdp_per_capita_usd"]>=40000)
df["lack_of_care_mln"]=df["population_millions"]*df["treatment_gap_pct"]*100
bad_countries=df[mask]
print (bad_countries["lack_of_care_mln", "country"])


# plt.plot(df['country'], df['depression_pct'], color='red', label='depression')
# plt.plot(df['social_medial'], df['anxiety_pct'], color='blue', label='anxiety')
plt.scatter(df['social_media_hours_daily'], df['youth_mh_crisis_score'], color = 'red', s=100, marker='o', label='Social Media Hours', alpha=0.4)

plt.show()

plt.plot(df["country"], df["depression_pct"], color="red", label="depression")
plt.plot(df["social_medial"], df["anxiety_pct"], color="blue", label="anxiety")
plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"], color="red", s=100, marker="o", label="Social Media Hours", alpha=0.4)
plt.show()