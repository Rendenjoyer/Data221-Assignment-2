import pandas as pd

crime = pd.read_csv("crime.csv")
crime["risk"] = "LowCrime"
crime.loc[crime["ViolentCrimePerPop"] >= 0.5, "risk"] = "HighCrime"

highAverage = crime[crime["risk"] == "HighCrime"]["PctUnemployed"].mean()
lowAverage = crime[crime["risk"] == "LowCrime"]["PctUnemployed"].mean()

print(f"High crime areas vs average unemployment {highAverage} and low average unemployment {lowAverage}")