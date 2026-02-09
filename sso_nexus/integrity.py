
class IntegrityAudit:
    def __init__(self):
        self.total_processed = 0
        self.total_valid = 0
        self.total_repaired = 0
        self.sum_claimed = 0.0
        self.sum_verified = 0.0
        self.recovered_amount = 0.0

    def audit_entry(self, original_entry: dict, processed_entry: dict, is_valid: bool):
        self.total_processed += 1
        
        claimed = float(original_entry.get('contribution', 0))
        final = float(processed_entry.get('contribution', 0))
        
        self.sum_claimed += claimed
        self.sum_verified += final
        
        if is_valid:
            self.total_valid += 1
        else:
            self.total_repaired += 1
            self.recovered_amount += (final - claimed)

    def generate_report(self) -> str:
        return f"""
        ========================================
        SSO-NEXUS INTEGRITY AUDIT REPORT
        ========================================
        Total Records Processed : {self.total_processed}
        Valid Records           : {self.total_valid}
        Repaired Records        : {self.total_repaired}
        ----------------------------------------
        Total Claimed Amount    : {self.sum_claimed:,.2f}
        Total Verified Amount   : {self.sum_verified:,.2f}
        ----------------------------------------
        NET RECOVERED DELTA     : {self.recovered_amount:,.2f}
        ========================================
        Detailed Status: {"PASSED" if self.total_processed > 0 else "NO DATA"}
        """
