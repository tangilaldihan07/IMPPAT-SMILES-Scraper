import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import time

# Automatically locate the Excel file in Downloads folder
downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
excel_file_name = "imppat_ids.xlsx"
excel_file = os.path.join(downloads_folder, excel_file_name)

if not os.path.exists(excel_file):
    print(f"Error: {excel_file_name} not found in Downloads folder ({downloads_folder})")
    exit()

# Read IMPPAT IDs from first column
df_ids = pd.read_excel(excel_file)
imppat_ids = df_ids['IMPPAT ID'].tolist()

data = []

for imppat_id in imppat_ids:
    try:
        url = f"https://cb.imsc.res.in/imppat/phytochemical-detailedpage/{imppat_id}"
        r = requests.get(url, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')

        # Get compound name
        h5_tag = soup.find('h5')
        compound_name = h5_tag.get_text(strip=True).replace("IMPPAT Phytochemical information:", "") if h5_tag else ""

        # Get SMILES
        smiles = ""
        smiles_tag = soup.find('strong', string="SMILES:")
        if smiles_tag:
            next_text = smiles_tag.find_next('text')
            if next_text:
                smiles = next_text.get_text(strip=True)

        if smiles:
            print(f"{imppat_id}: SMILES found ✅")
        else:
            print(f"{imppat_id}: SMILES not found ❌")

        data.append([imppat_id, compound_name, smiles])
        time.sleep(0.3)  # polite delay

    except Exception as e:
        print(f"{imppat_id}: Error fetching → {e}")

# Save CSV in Downloads folder
csv_file = os.path.join(downloads_folder, "IMPPAT_SMILES.csv")
df_out = pd.DataFrame(data, columns=['IMPPAT ID', 'Compound Name', 'SMILES'])
df_out.to_csv(csv_file, index=False)
print(f"\nCSV saved in Downloads folder: {csv_file} with {len(df_out)} compounds.")
