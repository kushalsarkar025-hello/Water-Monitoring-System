import matplotlib.pyplot as plt
# 1. LIST OF ALL WATER PARAMETERS......

PARAMETERS = [
    "TDS", "pH", "Turbidity", "Total Hardness", "Dissolved Oxygen",
    "Temperature", "Chloride", "Fluoride", "Nitrate", "Iron",
    "Electrical Conductivity", "BOD", "COD"
]

#2. SAFE DRINKING LIMITS......

SAFE_LIMITS = {
    "TDS": (None, 500),
    "pH": (6.5, 8.5),
    "Turbidity": (None, 5),
    "Total Hardness": (None, 200),
    "Chloride": (None, 250),
    "Fluoride": (None, 1.5),
    "Nitrate": (None, 45),
    "Iron": (None, 0.3)
}
