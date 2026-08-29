import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)

# Part specifications (millimeters)
target = 10.00
lower_spec = 9.90
upper_spec = 10.10

# Simulate 200 manufactured parts
measurements = np.random.normal(
    loc=10.03,
    scale=0.04,
    size=200
)

data = pd.DataFrame({
    "Part_Number": range(1, 201),
    "Diameter_mm": measurements
})

print(data.head())

data["Result"] = np.where(
    (data["Diameter_mm"] >= lower_spec) &
    (data["Diameter_mm"] <= upper_spec),
    "PASS",
    "FAIL"
)

print(data.head(10))

pass_count = (data["Result"] == "PASS").sum()
fail_count = (data["Result"] == "FAIL").sum()

print("\nInspection Results:")
print("Passed:", pass_count)
print("Failed:", fail_count)

defect_rate = (fail_count / len(data)) * 100

print(f"Defect Rate: {defect_rate:.2f}%")

data.to_csv("manufacturing_data.csv", index=False)

print("Manufacturing data saved to manufacturing_data.csv")

mean_diameter = data["Diameter_mm"].mean()
variance = data["Diameter_mm"].var()
std_deviation = data["Diameter_mm"].std()
minimum = data["Diameter_mm"].min()
maximum = data["Diameter_mm"].max()

print("\nProcess Statistics:")
print(f"Mean Diameter: {mean_diameter:.4f} mm")
print(f"Variance: {variance:.6f}")
print(f"Standard Deviation: {std_deviation:.4f} mm")
print(f"Minimum Diameter: {minimum:.4f} mm")
print(f"Maximum Diameter: {maximum:.4f} mm")

below_lsl = (data["Diameter_mm"] < lower_spec).sum()
above_usl = (data["Diameter_mm"] > upper_spec).sum()

print("\nDefect Breakdown:")
print("Below Lower Specification:", below_lsl)
print("Above Upper Specification:", above_usl)

mean_shift = mean_diameter - target

print("\nProcess Centering:")
print(f"Target Diameter: {target:.4f} mm")
print(f"Actual Mean: {mean_diameter:.4f} mm")
print(f"Mean Shift: {mean_shift:.4f} mm")

upper_control = mean_diameter + (3 * std_deviation)
lower_control = mean_diameter - (3 * std_deviation)

print("\nControl Limits:")
print(f"Upper Control Limit: {upper_control:.4f} mm")
print(f"Process Mean: {mean_diameter:.4f} mm")
print(f"Lower Control Limit: {lower_control:.4f} mm")

out_of_control = data[
    (data["Diameter_mm"] > upper_control) |
    (data["Diameter_mm"] < lower_control)
]

print("\nOut-of-Control Measurements:")
print(out_of_control)

print("\nNumber of Out-of-Control Points:", len(out_of_control))

plt.figure(figsize=(10, 6))

plt.plot(
    data["Part_Number"],
    data["Diameter_mm"],
    marker="o",
    markersize=3,
    linewidth=1,
    label="Diameter"
)

plt.axhline(mean_diameter, label="Process Mean")
plt.axhline(upper_control, linestyle="--", label="UCL")
plt.axhline(lower_control, linestyle="--", label="LCL")
plt.axhline(upper_spec, linestyle=":", label="USL")
plt.axhline(lower_spec, linestyle=":", label="LSL")

plt.xlabel("Part Number")
plt.ylabel("Diameter (mm)")
plt.title("Manufacturing Process Control Chart")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("control_chart.png", dpi=300)
plt.show()

cp = (upper_spec - lower_spec) / (6 * std_deviation)

cpk_upper = (upper_spec - mean_diameter) / (3 * std_deviation)
cpk_lower = (mean_diameter - lower_spec) / (3 * std_deviation)

cpk = min(cpk_upper, cpk_lower)

print("\nProcess Capability:")
print(f"Cp: {cp:.3f}")
print(f"Cpk: {cpk:.3f}")

print(f"Upper Cpk Component: {cpk_upper:.3f}")
print(f"Lower Cpk Component: {cpk_lower:.3f}")

plt.figure(figsize=(10, 6))

plt.hist(
    data["Diameter_mm"],
    bins=20,
    edgecolor="black",
    alpha=0.7
)

plt.axvline(target, linewidth=2, label="Target")
plt.axvline(lower_spec, linestyle="--", linewidth=2, label="LSL")
plt.axvline(upper_spec, linestyle="--", linewidth=2, label="USL")
plt.axvline(mean_diameter, linestyle=":", linewidth=2, label="Process Mean")

plt.xlabel("Diameter (mm)")
plt.ylabel("Frequency")
plt.title("Process Capability Distribution")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("process_capability.png", dpi=300)
plt.show()

# Simulated defect categories for Pareto analysis
defect_types = [
    "Oversized",
    "Surface Scratch",
    "Burr",
    "Discoloration"
]

defect_counts = [7, 5, 3, 2]

defect_data = pd.DataFrame({
    "Defect_Type": defect_types,
    "Count": defect_counts
})

defect_data = defect_data.sort_values(
    by="Count",
    ascending=False
).reset_index(drop=True)

defect_data["Cumulative_Count"] = defect_data["Count"].cumsum()
defect_data["Cumulative_Percent"] = (
    defect_data["Cumulative_Count"] /
    defect_data["Count"].sum()
) * 100

print("\nDefect Pareto Analysis:")
print(defect_data)

fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.bar(
    defect_data["Defect_Type"],
    defect_data["Count"]
)

ax1.set_xlabel("Defect Type")
ax1.set_ylabel("Defect Count")
ax1.set_title("Pareto Analysis of Manufacturing Defects")

ax2 = ax1.twinx()

ax2.plot(
    defect_data["Defect_Type"],
    defect_data["Cumulative_Percent"],
    marker="o"
)

ax2.set_ylabel("Cumulative Percentage (%)")
ax2.set_ylim(0, 110)

ax2.axhline(
    80,
    linestyle="--",
    label="80% Threshold"
)

ax2.legend(loc="lower right")

plt.tight_layout()
plt.savefig("pareto_chart.png", dpi=300)
plt.show()

# Simulate an unstable production run
unstable_measurements = np.random.normal(
    loc=10.00,
    scale=0.025,
    size=200
)

# Introduce a process shift for parts 121-140
unstable_measurements[120:140] += 0.10

unstable_data = pd.DataFrame({
    "Part_Number": range(1, 201),
    "Diameter_mm": unstable_measurements
})

baseline_mean = unstable_data["Diameter_mm"][:120].mean()
baseline_std = unstable_data["Diameter_mm"][:120].std()

unstable_ucl = baseline_mean + (3 * baseline_std)
unstable_lcl = baseline_mean - (3 * baseline_std)

unstable_data["Out_of_Control"] = (
    (unstable_data["Diameter_mm"] > unstable_ucl) |
    (unstable_data["Diameter_mm"] < unstable_lcl)
)

print("\nUnstable Process Analysis:")
print(f"Baseline Mean: {baseline_mean:.4f} mm")
print(f"UCL: {unstable_ucl:.4f} mm")
print(f"LCL: {unstable_lcl:.4f} mm")
print(
    "Out-of-Control Points:",
    unstable_data["Out_of_Control"].sum()
)

plt.figure(figsize=(10, 6))

plt.plot(
    unstable_data["Part_Number"],
    unstable_data["Diameter_mm"],
    marker="o",
    markersize=3,
    linewidth=1,
    label="Diameter"
)

plt.axhline(
    baseline_mean,
    label="Baseline Mean"
)

plt.axhline(
    unstable_ucl,
    linestyle="--",
    label="UCL"
)

plt.axhline(
    unstable_lcl,
    linestyle="--",
    label="LCL"
)

out_points = unstable_data[unstable_data["Out_of_Control"]]

plt.scatter(
    out_points["Part_Number"],
    out_points["Diameter_mm"],
    s=50,
    label="Out of Control",
    zorder=5
)

plt.xlabel("Part Number")
plt.ylabel("Diameter (mm)")
plt.title("Out-of-Control Manufacturing Process")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("out_of_control_chart.png", dpi=300)
plt.show()

# Simulate production after corrective action
improved_measurements = np.random.normal(
    loc=10.00,
    scale=0.02,
    size=200
)

improved_data = pd.DataFrame({
    "Part_Number": range(1, 201),
    "Diameter_mm": improved_measurements
})

improved_data["Result"] = np.where(
    (improved_data["Diameter_mm"] >= lower_spec) &
    (improved_data["Diameter_mm"] <= upper_spec),
    "PASS",
    "FAIL"
)

improved_mean = improved_data["Diameter_mm"].mean()
improved_std = improved_data["Diameter_mm"].std()

improved_fail_count = (
    improved_data["Result"] == "FAIL"
).sum()

improved_defect_rate = (
    improved_fail_count / len(improved_data)
) * 100

improved_cp = (
    (upper_spec - lower_spec) /
    (6 * improved_std)
)

improved_cpk_upper = (
    (upper_spec - improved_mean) /
    (3 * improved_std)
)

improved_cpk_lower = (
    (improved_mean - lower_spec) /
    (3 * improved_std)
)

improved_cpk = min(
    improved_cpk_upper,
    improved_cpk_lower
)

print("\nImproved Process Results:")
print(f"Mean: {improved_mean:.4f} mm")
print(f"Standard Deviation: {improved_std:.4f} mm")
print(f"Failed Parts: {improved_fail_count}")
print(f"Defect Rate: {improved_defect_rate:.2f}%")
print(f"Cp: {improved_cp:.3f}")
print(f"Cpk: {improved_cpk:.3f}")

comparison = pd.DataFrame({
    "Metric": [
        "Mean Diameter (mm)",
        "Standard Deviation (mm)",
        "Defect Rate (%)",
        "Cp",
        "Cpk"
    ],
    "Before": [
        mean_diameter,
        std_deviation,
        defect_rate,
        cp,
        cpk
    ],
    "After": [
        improved_mean,
        improved_std,
        improved_defect_rate,
        improved_cp,
        improved_cpk
    ]
})

print("\nBefore vs. After Process Improvement:")
print(comparison)

comparison.to_csv(
    "process_improvement_comparison.csv",
    index=False
)

improved_data.to_csv(
    "improved_manufacturing_data.csv",
    index=False
)

metrics = ["Cp", "Cpk"]
before_values = [cp, cpk]
after_values = [improved_cp, improved_cpk]

x = np.arange(len(metrics))
width = 0.35

plt.figure(figsize=(8, 6))

plt.bar(
    x - width / 2,
    before_values,
    width,
    label="Before"
)

plt.bar(
    x + width / 2,
    after_values,
    width,
    label="After"
)

plt.axhline(
    1.0,
    linestyle="--",
    label="Capability Threshold (1.0)"
)

plt.xticks(x, metrics)
plt.ylabel("Capability Index")
plt.title("Process Capability Before and After Improvement")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(
    "process_improvement_comparison.png",
    dpi=300
)
plt.show()
