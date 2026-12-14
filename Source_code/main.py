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
    {
        "source": "Tubewell Water",
        "TDS": 420.0, "pH": 7.4, "Turbidity": 1.0, "Total Hardness": 220.0,
        "Dissolved Oxygen": 5.5, "Temperature": 24.0, "Chloride": 130.0, "Fluoride": 0.8,
        "Nitrate": 20.0, "Iron": 0.4, "Electrical Conductivity": 650.0, "BOD": 1.0,
        "COD": 5.0,
        "limitations": [
            "May contain dissolved minerals.",
            "Iron and hardness may be elevated.",
            "Groundwater contaminants may be present."
        ],
        "filtration": [
            "Sediment filtration",
            "Iron removal if required",
            "Water softening if required",
            "RO only when testing indicates a need"
        ],
        "household": [
            "Washing",
            "Cleaning",
            "Gardening"
        ],
        "precautions": [
            "Test for arsenic and fluoride.",
            "Check nitrate concentration.",
            "Inspect and maintain the tubewell."
        ]
    },
    {
        "source": "Submersible Water",
        "TDS": 550.0, "pH": 7.8, "Turbidity": 0.8, "Total Hardness": 280.0,
        "Dissolved Oxygen": 4.5, "Temperature": 26.0, "Chloride": 180.0, "Fluoride": 1.2,
        "Nitrate": 35.0, "Iron": 0.6, "Electrical Conductivity": 850.0, "BOD": 0.8,
        "COD": 4.0,
        "limitations": [
            "May contain excess dissolved solids.",
            "Hardness may be high.",
            "Fluoride and other geological contaminants may occur."
        ],
        "filtration": [
            "Sediment filtration",
            "Iron removal if required",
            "RO if laboratory results justify it",
            "UV or validated disinfection where needed"
        ],
        "household": [
            "Cleaning",
            "Washing",
            "Gardening"
        ],
        "precautions": [
            "Test for arsenic, fluoride and nitrate.",
            "Do not assume deep water is safe.",
            "Conduct periodic laboratory testing."
        ]
    },


     {
        "source": "Groundwater",
        "TDS": 600.0, "pH": 7.6, "Turbidity": 1.2, "Total Hardness": 300.0,
        "Dissolved Oxygen": 4.0, "Temperature": 25.0, "Chloride": 220.0, "Fluoride": 1.5,
        "Nitrate": 40.0, "Iron": 0.8, "Electrical Conductivity": 950.0, "BOD": 1.2,
        "COD": 6.0,
        "limitations": [
            "May contain naturally occurring minerals.",
            "Arsenic and fluoride contamination are possible.",
            "Nitrate contamination may occur."
        ],
        "filtration": [
            "Treatment selected after laboratory analysis",
            "Specific arsenic or fluoride removal if required",
            "RO if justified by testing",
            "Validated disinfection"
        ],
        "household": [
            "Washing after suitability assessment",
            "Cleaning after suitability assessment"
        ],
        "precautions": [
            "Test for arsenic and heavy metals.",
            "Check nitrate and fluoride.",
            "Do not rely on appearance or taste."
        ]
    },

    {
        "source": "Rainwater",
        "TDS": 35.0, "pH": 6.2, "Turbidity": 2.0, "Total Hardness": 15.0,
        "Dissolved Oxygen": 8.0, "Temperature": 22.0, "Chloride": 8.0, "Fluoride": 0.1,
        "Nitrate": 2.0, "Iron": 0.05, "Electrical Conductivity": 55.0, "BOD": 0.5,
        "COD": 2.0,
        "limitations": [
            "May collect dust and bird droppings.",
            "Roofing materials can contaminate water.",
            "Storage tanks may support microbial growth."
        ],
        "filtration": [
            "First-flush diversion",
            "Sediment filtration",
            "Activated carbon if appropriate",
            "Validated disinfection"
        ],
        "household": [
            "Gardening",
            "Floor cleaning",
            "Toilet flushing"
        ],
        "precautions": [
            "Clean roof catchment areas.",
            "Maintain covered storage tanks.",
            "Test before drinking."
        ]
    },


    {
        "source": "Lake Water",
        "TDS": 300.0, "pH": 7.3, "Turbidity": 6.0, "Total Hardness": 160.0,
        "Dissolved Oxygen": 6.0, "Temperature": 27.0, "Chloride": 100.0, "Fluoride": 0.5,
        "Nitrate": 15.0, "Iron": 0.25, "Electrical Conductivity": 480.0, "BOD": 3.0,
        "COD": 12.0,
        "limitations": [
            "Algae may develop.",
            "Microbial contamination is possible.",
            "Organic matter may be present."
        ],
        "filtration": [
            "Coagulation and sedimentation",
            "Sand filtration",
            "Activated carbon if appropriate",
            "Validated disinfection"
        ],
        "household": [
            "Gardening after assessment",
            "Cleaning after appropriate treatment"
        ],
        "precautions": [
            "Check for algal blooms.",
            "Do not consume untreated water.",
            "Monitor seasonal changes."
        ]
    },


    {
        "source": "Canal Water",
        "TDS": 320.0, "pH": 7.4, "Turbidity": 7.0, "Total Hardness": 170.0,
        "Dissolved Oxygen": 6.5, "Temperature": 26.0, "Chloride": 120.0, "Fluoride": 0.6,
        "Nitrate": 16.0, "Iron": 0.3, "Electrical Conductivity": 510.0, "BOD": 3.5,
        "COD": 13.0,
        "limitations": [
            "Agricultural runoff may be present.",
            "Suspended particles may be high.",
            "Microbial contamination is possible."
        ],
        "filtration": [
            "Pre-filtration",
            "Sedimentation",
            "Sand filtration",
            "Validated disinfection"
        ],
        "household": [
            "Gardening after quality assessment",
            "Outdoor cleaning after assessment"
        ],
        "precautions": [
            "Check for pesticide contamination.",
            "Avoid direct consumption.",
            "Monitor nearby agricultural activity."
        ]
    },


     {
        "source": "Municipal Supply Water",
        "TDS": 220.0, "pH": 7.2, "Turbidity": 0.5, "Total Hardness": 120.0,
        "Dissolved Oxygen": 6.5, "Temperature": 23.0, "Chloride": 60.0, "Fluoride": 0.4,
        "Nitrate": 8.0, "Iron": 0.1, "Electrical Conductivity": 350.0, "BOD": 0.5,
        "COD": 3.0,
        "limitations": [
            "Quality may change during distribution.",
            "Old pipes may introduce contamination.",
            "Storage tanks may become contaminated."
        ],
        "filtration": [
            "Sediment filtration if necessary",
            "Activated carbon for suitable taste or odour issues",
            "UV where indicated and properly maintained"
        ],
        "household": [
            "Cooking after confirmation of supply quality",
            "Cleaning",
            "Washing"
        ],
        "precautions": [
            "Check local water-quality reports.",
            "Clean household storage tanks.",
            "Investigate sudden changes in water quality."
        ]
    },
