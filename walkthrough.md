# SSO-Nexus AI Implementation Walkthrough

## Overview
This document outlines the implementation of the **SSO-Nexus AI**, a system designed to verify and transform legacy social security data using formal mathematical models.

## Project Structure
```
sso_nexus_project/
├── data/
│   └── legacy_sapiens_mock.txt  # Mock legacy data file
├── sso_nexus/
│   ├── __init__.py
│   ├── core_identity.py         # Verification logic
│   ├── repair_functor.py        # Data correction logic
│   ├── parser.py                # Legacy file parser
│   └── integrity.py             # Audit & Checksum
└── main.py                      # Entry point script
```

## Core Components
### 1. Core Identity (`core_identity.py`)
Implements the `Verify(entry)` function.
- **Logic:** Checks if `Contribution == min(Salary, Ceiling) * Rate`.
- **Constraint:** Uses a strict mathematical equality check (with epsilon for float precision).

### 2. Repair Functor (`repair_functor.py`)
Implements the `Repair(entry)` function.
- **Logic:** If verification fails, recalculates the correct contribution based on the claimed salary.
- **Output:** Returns a modified entry with a `REPAIRED` status.

### 3. Matrix Parser (`parser.py`)
- **Logic:** Reads unstructured text files using regex patterns to extract user ID, salary, and contribution data, simulating the "convolution" over the text matrix.

### 4. Integrity Audit (`integrity.py`)
- **Logic:** Tracks the total claimed vs. verified amounts to calculate the "Net Recovered Delta", ensuring no value is lost during migration.

## How to Run
Prerequisites: Python 3.x installed.

1.  Navigate to the project root directory.
2.  Run the main script:
    ```bash
    python main.py
    ```

## Expected Output
The system will process the mock data and output a table showing valid vs. repaired entries, followed by an audit report.

```text
Initializing SSO-Nexus AI System...
Reading legacy data stream from: data\legacy_sapiens_mock.txt

USER ID         | SALARY     | CLAIMED    | STATUS     | VERIFIED  
---------------------------------------------------------------------------
1234567890123   | 15000.00   | 750.00     | VALID      | 750.00    
9876543210987   | 20000.00   | 1000.00    | REPAIRED   | 750.00    
4567891234567   | 10000.00   | 400.00     | REPAIRED   | 500.00    
...

========================================
SSO-NEXUS INTEGRITY AUDIT REPORT
========================================
Total Records Processed : 5
Valid Records           : 3
Repaired Records        : 2
----------------------------------------
...
NET RECOVERED DELTA     : -150.00
========================================
Detailed Status: PASSED
```

> **Note:** The negative delta indicates that in some cases (like the overpayment example), the system corrected the contribution *downwards* to the legal limit, saving the fund money.

## Database Remediation (2024-2025)
To fix existing corrupted data in the SSO Core database (e.g., duplicate records, underpayments, or null contributions from the last 2 years), use the remediation script.

### How to Run
1.  Ensure your corrupted DB export is at `data/dirty_db_2024_2025.csv`.
2.  Run the script:
    ```bash
    python remediate.py
    ```

### Expected Output
The script will generate a clean CSV file at `data/clean_db_2024_2025_remediated.csv` and show a summary:

```text
Initializing Database Remediation Protocol...
Reading corrupted DB export: data\dirty_db_2024_2025.csv
Writing clean data to: data\clean_db_2024_2025_remediated.csv

=== REMEDIATION SUMMARY ===
Total Processed : 6
Valid Records   : 2
Fixed Records   : 3
Duplicates Drop : 1
===========================
```
