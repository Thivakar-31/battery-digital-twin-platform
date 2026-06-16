import pybamm
import pandas as pd
import matplotlib.pyplot as plt
import os

# ============================================
# CREATE OUTPUT FOLDERS
# ============================================

os.makedirs("data", exist_ok=True)
os.makedirs("plots", exist_ok=True)

# ============================================
# LOAD MODEL
# ============================================

model = pybamm.lithium_ion.DFN()

# ============================================
# PARAMETER SET
# ============================================

parameter_values = pybamm.ParameterValues("Chen2020")

# ============================================
# EXPERIMENT
# ============================================

experiment = pybamm.Experiment([
    "Discharge at 1C until 2.5 V"
])

# ============================================
# SIMULATION
# ============================================

sim = pybamm.Simulation(
    model,
    parameter_values=parameter_values,
    experiment=experiment
)

print("Running simulation...")

solution = sim.solve()

print("Simulation complete.")

# ============================================
# EXTRACT RESULTS
# ============================================

time = solution["Time [s]"].entries

voltage = solution[
    "Terminal voltage [V]"
].entries

current = solution[
    "Current [A]"
].entries

temperature = solution[
    "X-averaged cell temperature [K]"
].entries

# SOC estimation

capacity = solution[
    "Discharge capacity [A.h]"
].entries

max_capacity = max(capacity)

soc = 100 * (
    1 - capacity / max_capacity
)

# ============================================
# CREATE DATAFRAME
# ============================================

df = pd.DataFrame({

    "Time_s": time,

    "Voltage_V": voltage,

    "Current_A": current,

    "Temperature_K": temperature,

    "SOC_percent": soc,

    "Capacity_Ah": capacity
})

# ============================================
# SAVE DATA
# ============================================

csv_path = "data/virtual_battery_results.csv"

df.to_csv(
    csv_path,
    index=False
)

print(f"\nSaved: {csv_path}")

# ============================================
# PLOT VOLTAGE
# ============================================

plt.figure(figsize=(8,5))

plt.plot(
    time,
    voltage
)

plt.title(
    "Battery Voltage vs Time"
)

plt.xlabel(
    "Time (s)"
)

plt.ylabel(
    "Voltage (V)"
)

plt.grid()

plt.savefig(
    "plots/voltage_curve.png",
    dpi=300
)

# ============================================
# PLOT TEMPERATURE
# ============================================

plt.figure(figsize=(8,5))

plt.plot(
    time,
    temperature
)

plt.title(
    "Temperature vs Time"
)

plt.xlabel(
    "Time (s)"
)

plt.ylabel(
    "Temperature (K)"
)

plt.grid()

plt.savefig(
    "plots/temperature_curve.png",
    dpi=300
)

# ============================================
# PLOT SOC
# ============================================

plt.figure(figsize=(8,5))

plt.plot(
    time,
    soc
)

plt.title(
    "SOC vs Time"
)

plt.xlabel(
    "Time (s)"
)

plt.ylabel(
    "SOC (%)"
)

plt.grid()

plt.savefig(
    "plots/soc_curve.png",
    dpi=300
)

plt.show()

# ============================================
# SUMMARY
# ============================================

print("\n================================")
print("VIRTUAL BATTERY SUMMARY")
print("================================")

print(
    f"Initial Voltage: {voltage[0]:.2f} V"
)

print(
    f"Final Voltage: {voltage[-1]:.2f} V"
)

print(
    f"Max Temperature: {max(temperature):.2f} K"
)

print(
    f"Final SOC: {soc[-1]:.2f} %"
)

print("================================")