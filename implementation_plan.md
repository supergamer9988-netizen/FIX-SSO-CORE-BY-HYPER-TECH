# Implementation Plan - Multi-Section Support (33, 39, 40)

## Goal
Update SSO-Nexus AI to process and verify data for all three major Social Security sections, as defined in the updated `config.json` and mock data.

## Proposed Changes

### 1. `sso_nexus/parser.py`
-   **Update Regex:** Modify `row_pattern` to capture the `SECTION` column.
-   **Output:** Include `section` in the yielded dictionary.

### 2. `sso_nexus/core_identity.py`
-   **Load Rules:** Update `__init__` to load specific rules for `section_33`, `section_39`, and `section_40` from self.config.
-   **Logic Switch:** Update `verify(entry)` to switch logic based on `entry['section']`:
    -   **Sec 33:** `min(salary, cap) * rate` (Existing)
    -   **Sec 39:** `contribution == 432`
    -   **Sec 40:** `contribution in [70, 100, 300]`

### 3. `sso_nexus/repair_functor.py`
-   **Logic Switch:** Update `repair(entry)`:
    -   **Sec 33:** Recalculate using Salary.
    -   **Sec 39:** Force contribution to 432.
    -   **Sec 40:** *Complex Case.* If invalid (e.g. 200), we cannot easily guess which tier they intended directly without history. For this iteration, we will **Flag as ERRROR** instead of auto-repairing, or default to checking if it matches a multiple? No, simpler to just flag or maybe repair to closest? Let's strictly repair Sec 39 and 33. For Sec 40, if invalid, mark status as `MANUAL_REVIEW`.

### 4. `sso_nexus/integrity.py`
-   No changes needed (logic is agnostic to section, just sums up values).


### 5. Time-Based Logic (2026/2569)
-   **Config Enhancement:** Support `time_based_overrides` array in `config.json`.
-   **Logic:** In `core_identity.py`, before applying rules, check `if entry.year >= override.effective_year` and merge the override settings into the base rules.

## Verification Plan
### Automated Test
-   Run `python main.py` using the updated `legacy_sapiens_mock.txt` which now contains mixed sections AND future data (2026).
-   **Expected Output:**
    -   Sec 33 (2024): Cap at 15,000.
    -   Sec 33 (2026): Cap at 17,500.
    -   Sec 39/40: Remains fixed/tiered as per rules.
