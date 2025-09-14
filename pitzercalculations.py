"""
Final PHREEQPy Script for Pitzer Activity Coefficients
Fixes list vs. array handling by converting selected output to pandas DataFrame.
"""

import pandas as pd
from phreeqpy.iphreeqc.phreeqc_dll import IPhreeqc

# Initialize PHREEQC with explicit DLL path
iph = IPhreeqc(r'C:\Program Files\USGS\IPhreeqcCOM 3.8.6-17100\bin\IPhreeqcCOM.dll')
iph.load_database(r'C:\Program Files\USGS\IPhreeqcCOM 3.8.6-17100\database\phreeqc.dat')

# Define your salts and concentrations
input_data = [
    {"salt": "NaCl",    "concentration": 0.2},
    # ... include all entries ...
    {"salt": "MgSO4",   "concentration": 2.0}
]

results = []

for entry in input_data:
    salt = entry["salt"]
    C = entry["concentration"]
    iph.run_string(f"""
SOLUTION 1
    units    mol/kgw
    temp     25
    density  1
    {salt}   {C}
END
SELECTED_OUTPUT
    reset
    high_precision     true
    activities         true
    activity_coefficients true
END
""")
    # Retrieve selected output as DataFrame
    df_out = iph.selected_output_to_dataframe()
    # The DataFrame has columns like 'Na+', 'Na+_activity', 'Na+_act_coeff'
    for col in df_out.columns:
        if col.endswith("_activity"):
            ion = col.replace("_activity", "")
            activity = df_out.at[0, col]
            coeff_col = ion + "_act_coeff"
            gamma = df_out.at[0, coeff_col] if coeff_col in df_out.columns else None
            results.append({
                "Salt": salt,
                "Concentration (M)": C,
                "Ion": ion,
                "Activity Coeff.": gamma,
                "Activity (mol/kgw)": activity
            })

# Export to Excel
pd.DataFrame(results).to_excel("pitzer_activity_coefficients.xlsx", index=False)
print("Generated: pitzer_activity_coefficients.xlsx")
