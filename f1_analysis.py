import pandas as pd
import numpy as np

# ==============================
# LOAD DATA
# ==============================

df = pd.read_csv("Formula1_2025Season_RaceResults.csv")

# ==============================
# CLEAN DATA
# ==============================

# Remove NC and DQ
df = df[~df['Position'].isin(['NC', 'DQ'])]

# Convert Position to numeric
df['Position'] = pd.to_numeric(df['Position'])

# Convert Fastest Lap Time to seconds
df[['min', 'sec', 'ms']] = df['Fastest Lap Time'].str.split(r'[:\.]', expand=True)
df['Fastest Lap Time (s)'] = (
    df['min'].astype(int) * 60 +
    df['sec'].astype(int) +
    df['ms'].astype(int) / 1000
)

# Positions Gained (needed for multiple analyses)
df['Positions Gained'] = df['Starting Grid'] - df['Position']

# ==============================
# 1️⃣ Most Consistent Driver
# ==============================

consistency = df.groupby('Driver')['Position'].std()
print("Most Consistent Driver:")
print(consistency.sort_values().head(1))

# ==============================
# 2️⃣ Fastest Average Lap
# ==============================

avg_lap = df.groupby('Driver')['Fastest Lap Time (s)'].mean()
print("\nFastest Average Lap:")
print(avg_lap.sort_values().head(1))

# ==============================
# 3️⃣ Grid vs Final Position Correlation
# ==============================

correlation = df['Starting Grid'].corr(df['Position'])
print("\nGrid vs Position Correlation:")
print(round(correlation, 4))

# ==============================
# 4️⃣ Best Constructor
# ==============================

best_team = df.groupby('Team')['Points'].sum()
print("\nBest Constructor:")
print(best_team.sort_values(ascending=False).head(1))

# ==============================
# 5️⃣ Most Positions Gained
# ==============================

gained = df.groupby('Driver')['Positions Gained'].mean()
print("\nMost Positions Gained:")
print(gained.sort_values(ascending=False).head(1))

# ==============================
# 6️⃣ Fastest Lap vs Winning
# ==============================

lap_win_corr = df['Fastest Lap Time (s)'].corr(df['Position'])
print("\nFastest Lap vs Position Correlation:")
print(round(lap_win_corr, 4))

# ==============================
# 7️⃣ Most Competitive Track
# ==============================

track_comp = df.groupby('Track')['Fastest Lap Time (s)'].apply(lambda x: x.max() - x.min())
print("\nMost Competitive Track:")
print(track_comp.sort_values().head(1))

# ==============================
# 8️⃣ Most Points Per Race
# ==============================

points_per_race = df.groupby('Driver')['Points'].mean()
print("\nMost Points Per Race:")
print(points_per_race.sort_values(ascending=False).head(1))

# ==============================
# 9️⃣ Most Improved Driver (First vs Last Race)
# ==============================

# FIX: Sort by Race (not Points) to get actual first and last race
df_sorted = df.sort_values('Race')
first_race = df_sorted.groupby('Driver').first()
last_race  = df_sorted.groupby('Driver').last()
improvement = first_race['Position'] - last_race['Position']
print("\nMost Improved Driver:")
print(improvement.sort_values(ascending=False).head(1))

# ==============================
# 🔟 Most Points — Team
# ==============================

team_points = df.groupby('Team')['Points'].sum()
print("\nTop Team by Total Points:")
print(team_points.sort_values(ascending=False).head(1))

# Drivers sorted by total points
driver_pts_sorted = df.groupby('Driver')['Points'].sum().sort_values(ascending=False)
all_drivers = driver_pts_sorted.index.tolist()

# Teams sorted by points
team_pts_sorted = df.groupby('Team')['Points'].sum().sort_values(ascending=False)


track_gaps = track_comp.sort_values()
