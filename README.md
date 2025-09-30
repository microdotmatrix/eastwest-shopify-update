# Shopify Inventory Sync Tool

This repository contains Python scripts to synchronize inventory quantities from EastWest Trading's inventory system to Shopify's inventory management system.

## Overview

The workflow consists of two main steps:
1. **Process EastWest CSV** - Add SKU prefixes to EastWest product codes
2. **Sync to Shopify** - Update Shopify inventory quantities based on EastWest data

## Prerequisites

- Python 3.x installed
- Access to EastWest inventory export (from [eastwest-inventory](https://github.com/microdotmatrix/eastwest-inventory))
- Access to Shopify inventory export from HBH Connection Store

## Files

- `process_csv.py` - Adds `EW_DM-` prefix to EastWest product codes
- `sync_inventory.py` - Syncs quantities from EastWest to Shopify inventory
- `EastWest.csv` - Raw EastWest inventory export (input)
- `EastWest_updated.csv` - Processed EastWest data with prefixed SKUs (intermediate)
- `inventory_export.csv` - Shopify inventory export (input)
- `inventory_export_updated.csv` - Updated Shopify inventory ready for import (output)

## Setup

1. Clone or download this repository
2. Ensure Python 3.x is installed on your system
3. No additional dependencies required (uses Python standard library only)

## Usage

### Step 1: Export EastWest Inventory

1. Navigate to the [eastwest-inventory](https://github.com/microdotmatrix/eastwest-inventory) repository
2. Run the export script:
   ```bash
   pnpm run export
   ```
3. Copy the generated CSV output to this directory as `EastWest.csv`

### Step 2: Export Shopify Inventory

1. Log in to Shopify admin for HBH Connection Store
2. Navigate to: **Products > Inventory > East West Trading** (saved view)
3. Click **Export**
4. Set export options:
   - States: **All states**
   - Variants: **50+ variants matching your search**
5. Download and save as `inventory_export.csv` in this directory

### Step 3: Process EastWest CSV

Run the processing script to add SKU prefixes:

```bash
python process_csv.py
```

This will:
- Read `EastWest.csv`
- Add `EW_DM-` prefix to all product codes
- Output to `EastWest_updated.csv`

### Step 4: Sync Inventory Quantities

Run the sync script to update Shopify inventory:

```bash
python sync_inventory.py
```

This will:
- Read quantities from `EastWest_updated.csv` (column: `UnitOnHand`)
- Match products by SKU (EastWest `ProdCode` → Shopify `SKU`)
- Update the `On hand (new)` column in the Shopify inventory
- Output to `inventory_export_updated.csv`
- Display sync statistics and sample matches

### Step 5: Import to Shopify

1. Return to Shopify admin
2. Navigate to: **Products > Inventory**
3. Click **Import**
4. Upload `inventory_export_updated.csv`
5. Review and confirm the import

## How It Works

### Matching Logic

The sync script matches products between systems using:
- **EastWest**: `ProdCode` column (with `EW_DM-` prefix)
- **Shopify**: `SKU` column

The script handles both formats:
- Direct match: `EW_DM-12345` → `EW_DM-12345`
- Prefixed match: `12345` → `EW_DM-12345`

### Quantity Updates

- **Source**: EastWest `UnitOnHand` column
- **Target**: Shopify `On hand (new)` column

Only matching SKUs are updated; non-matching rows remain unchanged.

## Output

The sync script provides detailed feedback:
- Total rows processed
- Number of matches found
- Sample of updated products with quantities
- Location of output file

Example output:
```
Reading EastWest inventory data...
Loaded 150 products from EastWest file
Processing inventory export file...
Updated EW_DM-12345: On hand (new) = 42
...

Sync completed!
Total inventory rows processed: 200
Matches found and updated: 145
Updated file saved as: inventory_export_updated.csv

Sample matches:
  EW_DM-12345: 42 units
  EW_DM-67890: 18 units
  ...
```

## Troubleshooting

### "On hand (new) column not found"
- Ensure you're using the latest Shopify inventory export format
- Verify the export includes the "On hand (new)" column

### No matches found
- Verify `EastWest_updated.csv` has the `EW_DM-` prefix applied
- Check that SKUs in Shopify match the EastWest product codes
- Ensure both CSV files use UTF-8 encoding

### Encoding issues
- The scripts handle UTF-8 and UTF-8-BOM encoding automatically
- If you encounter issues, verify your CSV files are saved with UTF-8 encoding

## Notes

- Always backup your Shopify inventory before importing updates
- Review the `inventory_export_updated.csv` file before importing to Shopify
- The scripts preserve all original columns and only update quantities
- Unmatched products in Shopify remain unchanged

## Support

For issues with:
- **EastWest export**: See [eastwest-inventory](https://github.com/microdotmatrix/eastwest-inventory)
- **This sync tool**: Check the console output for error messages and verify file formats
