
import os
import sys
import csv
from datetime import datetime

# Ensure the module path is correct
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sso_nexus.core_identity import CoreIdentity
from sso_nexus.repair_functor import RepairFunctor

def remediate_database():
    print("Initializing Database Remediation Protocol...")
    
    # Initialize with config, not hardcoded values
    verifier = CoreIdentity()
    repair_unit = RepairFunctor(verifier)
    
    input_path = os.path.join("data", "dirty_db_2024_2025.csv")
    output_path = os.path.join("data", "clean_db_2024_2025_remediated.csv")
    
    unique_keys = set()
    cleaned_records = []
    stats = {"processed": 0, "fixed": 0, "duplicates": 0, "valid": 0}

    print(f"Reading corrupted DB export: {input_path}")
    
    with open(input_path, 'r', encoding='utf-8') as f_in:
        reader = csv.DictReader(f_in)
        
        for row in reader:
            stats["processed"] += 1
            
            # 1. Duplicate Check (User + Year + Month)
            record_key = f"{row['USER_ID']}-{row['YEAR']}-{row['MONTH']}"
            if record_key in unique_keys:
                stats["duplicates"] += 1
                continue # Skip duplicate
            unique_keys.add(record_key)
            
            # Map CSV columns to Nexus Schema
            # Handle potential non-numeric/missing values cleanly
            try:
                salary = float(row['SALARY']) if row['SALARY'] and row['SALARY'].strip() else 0.0
                # If contrib is NULL or invalid, treat as 0
                contrib_str = row['CONTRIB'].split('#')[0].strip() # Remove comments if any
                if contrib_str.upper() == 'NULL' or not contrib_str:
                    contrib = 0.0
                else:
                    contrib = float(contrib_str)
            except ValueError:
                salary = 0.0
                contrib = 0.0

            nexus_entry = {
                'user_id': row['USER_ID'],
                'salary': salary,
                'contribution': contrib,
                'year': row['YEAR'],
                'month': row['MONTH'],
                'original_status': row['STATUS'].split('#')[0].strip()
            }

            # 2. Verify & Repair
            is_valid, _ = verifier.verify(nexus_entry)
            
            if is_valid:
                final_entry = nexus_entry
                final_entry['remediation_status'] = 'VALID'
                stats["valid"] += 1
            else:
                final_entry = repair_unit.repair(nexus_entry)
                final_entry['remediation_status'] = 'REMEDIATED'
                stats["fixed"] += 1
            
            cleaned_records.append(final_entry)

    # 3. Write Clean Data
    print(f"Writing clean data to: {output_path}")
    with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
        fieldnames = ['user_id', 'year', 'month', 'salary', 'contribution', 'original_status', 'status', 'note', 'remediation_status']
        writer = csv.DictWriter(f_out, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned_records)

    print("\n=== REMEDIATION SUMMARY ===")
    print(f"Total Processed : {stats['processed']}")
    print(f"Valid Records   : {stats['valid']}")
    print(f"Fixed Records   : {stats['fixed']}")
    print(f"Duplicates Drop : {stats['duplicates']}")
    print("===========================")

if __name__ == "__main__":
    remediate_database()
