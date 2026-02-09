
import os
import sys

# Ensure the module path is correct
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sso_nexus.core_identity import CoreIdentity
from sso_nexus.repair_functor import RepairFunctor
from sso_nexus.parser import MatrixParser
from sso_nexus.integrity import IntegrityAudit

def main():
    print("Initializing SSO-Nexus AI System...")
    
    # 1. Setup Components
    verifier = CoreIdentity(salary_ceiling=15000, contribution_rate=0.05)
    repair_unit = RepairFunctor(verifier)
    auditor = IntegrityAudit()
    
    data_path = os.path.join("data", "legacy_sapiens_mock.txt")
    parser = MatrixParser(data_path)
    
    print(f"Reading legacy data stream from: {data_path}\n")
    print(f"{'USER ID':<15} | {'SEC':<4} | {'PERIOD':<8} | {'CLAIMED':<10} | {'STATUS':<15} | {'VERIFIED':<10} | {'NOTE'}")
    print("-" * 110)

    # 2. Process Stream
    for entry in parser.parse():
        is_valid, expected, note = verifier.verify(entry)
        
        if is_valid:
            final_entry = entry
            status = "VALID"
            final_val = entry['contribution']
        else:
            final_entry = repair_unit.repair(entry)
            status = final_entry.get('status', 'REPAIRED')
            final_val = final_entry.get('contribution', 0.0)
        
        # 3. Audit
        # Check if audit_entry needs update? The audit logic sums 'contribution', which still exists.
        # But wait, audit logic takes (original, processed, is_valid).
        # We need to make sure 'processed' has 'contribution' set correctly even for VALID cases.
        # In this loop `final_entry` is strictly the dict.
        auditor.audit_entry(entry, final_entry, is_valid)
        
        # Display
        print(f"{entry['user_id']:<15} | {entry['section']:<4} | {entry['period']:<8} | {entry['contribution']:<10.2f} | {status:<15} | {final_val:<10.2f} | {note if is_valid else final_entry.get('note')}")

    # 4. Final Report
    print(auditor.generate_report())

if __name__ == "__main__":
    main()
