import matplotlib.pyplot as plt
# 1. ............LIST OF ALL WATER PARAMETERS................

PARAMETERS = [
    "TDS", "pH", "Turbidity", "Total Hardness", "Dissolved Oxygen",
    "Temperature", "Chloride", "Fluoride", "Nitrate", "Iron",
    "Electrical Conductivity", "BOD", "COD"
]

#2. ................SAFE DRINKING LIMITS....................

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

#3. DATA_BASE OF DIFFERENT WATER SOURCES....................
WATER_DATA = [
    {
        # 1. ....Details of the River Water.................
        "source": "River Water",

        # Parameter Details of the River Water..............
        "TDS": 280.0, 
        "pH": 7.2,
        "Turbidity": 8.0, 
        "Total Hardness": 150.0,
        "Dissolved Oxygen": 7.0, 
        "Temperature": 25.0, 
        "Chloride": 90.0, 
        "Fluoride": 0.5,
        "Nitrate": 12.0, 
        "Iron": 0.2,
        "Electrical Conductivity": 450.0, 
        "BOD": 4.0,
        "COD": 15.0,

        
        #  limitaions of the River Water ...................
        "limitations": [
            "May contain sewage and industrial contamination.",
            "Can have high suspended particles.",
            "Microbial contamination is possible."
        ],

        #  filtration processes of the River Water ..........
        "filtration": [
            "Coagulation and sedimentation",
            "Sand filtration",
            "Activated carbon where appropriate",
            "Validated disinfection"
        ],

        #  Household uses of the River Water .................
        "household": [
            "Gardening after suitable quality assessment",
            "Cleaning after appropriate treatment"
        ],

        #  Precautions  to be taken for River Water ..........
        "precautions": [
            "Do not drink untreated river water.",
            "Check microbial and chemical contamination.",
            "Use an appropriate treatment system."
        ]
    },
    {
        "source": "Pond Water",
        "TDS": 350.0, "pH": 7.5, "Turbidity": 12.0, "Total Hardness": 180.0,
        "Dissolved Oxygen": 5.0, "Temperature": 28.0, "Chloride": 110.0, "Fluoride": 0.6,
        "Nitrate": 18.0, "Iron": 0.3, "Electrical Conductivity": 550.0, "BOD": 6.0,
        "COD": 22.0,
        "limitations": [
            "May contain algae and microorganisms.",
            "Organic contamination may be present.",
            "Turbidity may be high."
        ],
        "filtration": [
            "Pre-filtration",
            "Coagulation and sedimentation",
            "Sand filtration",
            "Validated disinfection"
        ],
        "household": [
            "Gardening after assessment",
            "Outdoor cleaning after assessment"
        ],
        "precautions": [
            "Avoid direct consumption.",
            "Check for algal contamination.",
            "Prevent contamination near the pond."
        ]
    },
    
