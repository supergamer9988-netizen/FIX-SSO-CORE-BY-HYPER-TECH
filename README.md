# SSO-Nexus AI 🛡️
> **Legacy Data Verification & Transformation Middleware for Social Security Office**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Status](https://img.shields.io/badge/Status-Production%20Ready-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

**SSO-Nexus AI** is a deterministic, Formal Verification engine designed to bridge the gap between the legacy **Sapiens Mainframe** and the modern **SSO Core** system. It ensures 100% data integrity for Thai Social Security contributions.

## 🚀 Key Features

*   **Zero-Hallucination:** Uses mathematical formal verification, not generative guessing.
*   **Time-Traveling Logic:** Automatically adjusts rules based on transaction year (e.g., handling the 2026 Salary Cap increase to 17,500 THB).
*   **Multi-Section Support:**
    *   **Section 33:** Wage-based calculation (5%).
    *   **Section 39:** Voluntary fixed rate (432 THB).
    *   **Section 40:** Tiered fixed rates (70, 100, 300 THB).
*   **Auto-Repair:** Automatically corrects precision errors and format mismatches (Repair Functor).

## 📂 Project Structure

```bash
sso-nexus-ai/
├── sso_nexus/          # Core Logic Modules
│   ├── core_identity.py    # Verification Engine (Math Laws)
│   ├── repair_functor.py   # Data Repair Logic
│   └── parser.py           # Legacy Text Parser (Regex)
├── data/               # Mock Data for Testing
├── config.json         # Business Rules (Salary Caps, Rates)
├── main.py             # Main ETL Pipeline Script
├── remediate.py        # Script for Cleaning Old Dirty DBs
└── run_production.bat  # Production Batch Script
```

## 🛠️ Usage

### 1. Daily ETL Run (Migration)
To process daily exports from Sapiens:
```bash
python main.py
```

### 2. Database Remediation (Cleaning)
To fix corrupted historical data (duplicates/errors):
```bash
python remediate.py
```

### 3. Configuration
Adjust business rules in `config.json` without touching code:
```json
"time_based_overrides": [
    {
        "effective_year": 2026,
        "section_33": { "salary_ceiling": 17500.00 }
    }
]
```

## 📄 Documentation
*   [Technical Blueprint](technical_blueprint.md) - Mathematical model details.
*   [Integration Strategy](integration_strategy.md) - Deployment guide.
*   [Accuracy Whitepaper](accuracy_whitepaper.md) - Why it's 100% accurate.

## 🤝 Contributing
1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---
*Developed for the Social Security Office Modernization Project.*
