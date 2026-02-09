
from .core_identity import CoreIdentity

class RepairFunctor:
    def __init__(self, core_verifier: CoreIdentity):
        self.verifier = core_verifier

    def repair(self, entry: dict) -> dict:
        """
        Refines the data entry by recalculating using Core Identity.
        """
        refined_entry = entry.copy()
        
        try:
            salary = float(entry.get('salary', 0))
            section = str(entry.get('section', '33'))
            year = int(entry.get('year', 2024))
            
            # Recalculate using the trusted Core Identity function
            expected_contrib, note = self.verifier.calculate_expected_contribution(salary, section, year)
            
            # Special handling for Sec 40: Manual Review if invalid
            if section == "40" and expected_contrib == -1:
                 refined_entry['status'] = 'MANUAL_REVIEW'
                 refined_entry['note'] = "Invalid Sec 40 Tier. Cannot auto-repair."
                 return refined_entry

            refined_entry['contribution'] = expected_contrib
            refined_entry['status'] = 'REPAIRED'
            refined_entry['note'] = f"Fixed using {note}"
            
            return refined_entry
        except Exception as e:
            refined_entry['status'] = 'ERROR'
            refined_entry['note'] = str(e)
            return refined_entry
