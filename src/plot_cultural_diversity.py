import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==================================================
# CONFIGURATION
# ==================================================
csv_path = Path("data\cultural_diversity_f10_q20.csv")  
FIGSIZE = (7, 4.5)

# ==================================================
# LOAD NETLOGO CSV (ROBUST PARSER)
# ==================================================
with open(csv_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Find the data header
start_idx = None
for i, line in enumerate(lines):
    if line.strip() == '"x","y","color","pen down?"':
        start_idx = i + 1
        break

if start_idx is None:
    raise RuntimeError("No se encontró la cabecera de datos ('x','y').")

# Read raw data
df = pd.read_csv(
    csv_path,
    skiprows=start_idx,
    names=["time", "diversity", "color", "pen"]
)

# Convert to numeric and clean
df["time"] = pd.to_numeric(df["time"], errors="coerce")
df["diversity"] = pd.to_numeric(df["diversity"], errors="coerce")
df = df.dropna(subset=["time", "diversity"])

# ==================================================
# RECONSTRUCT TIME SERIES
# ==================================================
# NetLogo may export multiple points per tick
# Keep the last valid value per time step
df = df.groupby("time", as_index=False).last()
df = df.sort_values("time")

# ==================================================
# REMOVE EXPORT ARTIFACT (FINAL SPIKE)
# ==================================================
# If the last point shows a non-physical increase, drop it
if len(df) > 1 and df.iloc[-1]["diversity"] > df.iloc[-2]["diversity"]:
    df = df.iloc[:-1]

# ==================================================
# PLOT
# ==================================================
plt.figure(figsize=FIGSIZE)
plt.plot(
    df["time"],
    df["diversity"],
    linewidth=2
)

plt.xlabel("Time (ticks)")
plt.ylabel("Cultural diversity")
plt.title("Temporal evolution of cultural diversity\n(Axelrod model)")

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
