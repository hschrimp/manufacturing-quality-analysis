# Manufacturing Quality and Process Capability Analysis

## Overview

This project analyzes a simulated manufacturing process using Python and
statistical quality-control techniques. The analysis evaluates process
performance, identifies defects and process instability, and measures the
effect of corrective process improvements.

The simulated process manufactures parts with a target diameter of 10.00 mm
and specification limits of 9.90 mm to 10.10 mm.

## Tools

- Python
- NumPy
- pandas
- Matplotlib
- Statistical Process Control (SPC)
- Process Capability Analysis

## Analysis

The project includes:

- Simulation of manufacturing measurement data
- Pass/fail inspection using specification limits
- Mean, variance, and standard deviation analysis
- Defect-rate calculation
- Control-limit calculation
- Statistical process control charts
- Identification of out-of-control measurements
- Cp and Cpk process capability analysis
- Pareto defect analysis
- Before-and-after process improvement comparison

## Initial Process Results

The original manufacturing process produced 200 simulated parts.

- Mean diameter: 10.0284 mm
- Standard deviation: 0.0372 mm
- Defect rate: 3.50%
- Failed parts: 7
- Cp: 0.895
- Cpk: 0.641

All seven dimensional failures exceeded the upper specification limit.

The process was statistically stable under the initial control-chart analysis,
but it was not capable of consistently meeting specification requirements.
The process was shifted toward the upper specification limit and exhibited
excessive variation.

## Process Instability Detection

A separate production run was simulated with an intentional process shift.

Control limits were established using the first 120 measurements as the
baseline. A process shift was introduced for parts 121 through 140.

The statistical process control analysis detected 19 out-of-control
measurements, demonstrating the ability of control charts to identify process
instability.

## Pareto Analysis

Simulated defect categories were analyzed using a Pareto chart.

The largest defect categories were:

1. Oversized parts
2. Surface scratches
3. Burrs
4. Discoloration

Oversized parts represented 41.18% of recorded defect occurrences,
while the three largest categories accounted for 88.24%.

## Process Improvement

A corrective process change was simulated by recentering the process and
reducing variation.

### Before Improvement

- Mean: 10.0284 mm
- Standard deviation: 0.0372 mm
- Defect rate: 3.50%
- Cp: 0.895
- Cpk: 0.641

### After Improvement

- Mean: 9.9983 mm
- Standard deviation: 0.0199 mm
- Defect rate: 0.00%
- Cp: 1.677
- Cpk: 1.648

The improved process was more closely centered on the target,
showed substantially lower variation, eliminated defects in the
simulated production sample, and demonstrated substantially higher
process capability.

## Output Files

- `manufacturing_data.csv` - Original simulated production measurements
- `improved_manufacturing_data.csv` - Measurements after corrective action
- `process_improvement_comparison.csv` - Before-and-after quality metrics
- `control_chart.png` - Initial process control chart
- `process_capability.png` - Initial capability distribution
- `pareto_chart.png` - Defect Pareto analysis
- `out_of_control_chart.png` - Detection of the simulated process shift
- `process_improvement_comparison.png` - Cp and Cpk before/after comparison

## How to Run

Install the required Python packages:

`pip install numpy pandas matplotlib`

Run:

`python quality_analysis.py`

The program performs the statistical analysis, prints the results,
saves the processed datasets, and generates the project visualizations.
