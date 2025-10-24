# IMPPAT SMILES Scraper

This Python script fetches **SMILES** representations for compounds from the **IMPPAT database** using their IDs. It reads a list of IMPPAT IDs from an Excel file and generates a CSV file containing the corresponding SMILES.  

The script provides live terminal updates, printing whether a SMILES is found or not for each compound.

---

## Features

- Reads IMPPAT IDs from an Excel file (`imppat_ids.xlsx`)  
- Generates a CSV file (`imppat_smiles.csv`) with SMILES  
- Prints live progress in the terminal: `Found` / `Not Found`  
- Handles missing data gracefully  

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/IMPPAT-SMILES-Scraper.git
cd IMPPAT-SMILES-Scraper

2. Install required Python packages:

pip install -r requirements.txt


Requirements: pandas, openpyxl, requests, beautifulsoup4

