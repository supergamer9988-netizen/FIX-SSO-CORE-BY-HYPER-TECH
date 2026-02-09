
import json
import os

class CoreIdentity:
    def __init__(self, config_path: str = "config.json"):
        self.config = self._load_config(config_path)
        self.default_rules = self.config.get("default_rules", {})
        self.time_overrides = self.config.get("time_based_overrides", [])
        self.global_settings = self.config.get("global_settings", {})

    def _load_config(self, path: str) -> dict:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        abs_path = os.path.join(base_dir, path)
        try:
            with open(abs_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print(f"[WARN] Config not found at {abs_path}, using defaults.")
            return {}

    def _get_rules_for_entry(self, section: str, year: int) -> dict:
        """Determines the active ruleset based on Section and Year (Time-Based)"""
        # 1. Start with default rules for the section
        rules = self.default_rules.get(f"section_{section}", {}).copy()
        
        # 2. Apply time-based overrides
        for override in self.time_overrides:
            if year >= override.get("effective_year", 9999):
                override_rules = override.get(f"section_{section}", {})
                rules.update(override_rules) # Merge/Overwrite
        
        return rules

    def calculate_expected_contribution(self, salary: float, section: str, year: int) -> tuple[float, str]:
        """
        Calculates expected contribution based on Section logic.
        Returns: (ExpectedAmount, LogicDescription)
        """
        rules = self._get_rules_for_entry(section, year)
        
        if section == "33":
            ceiling = rules.get("salary_ceiling", 15000.0)
            rate = rules.get("contribution_rate", 0.05)
            min_contrib = rules.get("min_contribution", 83.0)
            
            base = min(salary, ceiling)
            contrib = max(base * rate, min_contrib)
            return contrib, f"Sec33(Cap={ceiling}, Rate={rate})"
            
        elif section == "39":
            fixed = rules.get("fixed_contribution", 432.0)
            return fixed, "Sec39(Fixed)"
            
        elif section == "40":
            allowed = rules.get("allowed_contributions", [])
            # Sec 40 is voluntary, we can't calculate 'expected' from salary (which is 0).
            # We just verify if the reported amount is in the allowed list.
            # If we return -1, it means "Check validity against list later"
            return -1, f"Sec40(Allowed={allowed})"
            
        return 0.0, "UnknownSection"

    def verify(self, entry: dict) -> tuple[bool, float, str]:
        """
        Verifies entry. Returns (IsValid, ExpectedAmount, Note)
        """
        try:
            section = str(entry.get('section', '33'))
            year = int(entry.get('year', 2024))
            salary = float(entry.get('salary', 0))
            reported_contrib = float(entry.get('contribution', 0))
            
            expected_contrib, logic_note = self.calculate_expected_contribution(salary, section, year)
            
            # Logic for Sec 40
            if section == "40":
                rules = self._get_rules_for_entry(section, year)
                allowed = rules.get("allowed_contributions", [])
                if reported_contrib in allowed:
                    return True, reported_contrib, logic_note
                else:
                    return False, 0.0, f"Invalid Sec40 Option. Must be one of {allowed}"

            # Logic for Sec 33 and 39
            epsilon = self.global_settings.get("allow_decimal_mismatch", 0.05)
            is_valid = abs(expected_contrib - reported_contrib) < epsilon
            
            return is_valid, expected_contrib, logic_note

        except (ValueError, TypeError) as e:
            return False, 0.0, f"Error: {str(e)}"
