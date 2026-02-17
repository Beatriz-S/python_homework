"""Assignment 12 Task 3: Interactive Plotly wind scatter plot."""

import os

import pandas as pd
import plotly.express as px
import plotly.data as pldata

df = pldata.wind(return_type="pandas")

print("First 10 lines:")
print(df.head(10))
print("\nLast 10 lines:")
print(df.tail(10))

# Clean strength: convert to float using str.replace() with regex
# Remove range suffix ("0-1" -> "0"), trailing plus ("6+" -> "6"), units, etc.
df["strength"] = (
    df["strength"]
    .astype(str)
    .str.replace(r"-\d+\.?\d*", "", regex=True)
    .str.replace(r"\+", "", regex=True)
    .str.replace(r"\s*m/s", "", regex=True)
    .str.replace(r"[^\d.]", "", regex=True)
)
df["strength"] = pd.to_numeric(df["strength"], errors="coerce").fillna(0).astype(float)

fig = px.scatter(
    df, x="strength", y="frequency", color="direction", title="Wind: Strength vs Frequency"
)
fig.write_html("wind.html")
fig.show()

# Save and verify
if os.path.exists("wind.html"):
    print("\nSaved wind.html. Open it in a browser to verify the plot.")
