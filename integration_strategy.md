# SSO-Nexus AI: Integration Strategy for Thai Social Security Office

## 1. High-Level Workflow
To use this system with the actual SSO infrastructure, we do not touch the Sapiens Mainframe code directly. Instead, we use an **"Extract-Transform-Load" (ETL)** approach.

```mermaid
graph LR
    A[Sapiens Mainframe] -->|Export Text/Tape| B(Staging Server)
    B -->|Read Files| C{SSO-Nexus AI}
    C -->|Verify & Repair| D[Cleaned Data Staging]
    D -->|Import via API/SQL| E[SSO Core (Oracle)]
    C -->|Audit Report| F[Committee Dashboard]
```

## 2. Step-by-Step Implementation

### Step 1: Data Extraction (Safe Zone)
*   **Action:** IT Officers schedule a nightly batch job on the Sapiens Mainframe to export daily transaction logs as flat text files (e.g., `EBCDIC` converted to `ASCII` text).
*   **Path:** Save these files to a secure internal server (Staging Area), e.g., `\\10.x.x.x\sapiens_export\`.

### Step 2: Nexus AI Processing (The Filter)
*   **Action:** Deploy the **SSO-Nexus AI** Python engine on a Linux/Windows server with access to the Staging Area.
*   **Configuration:** 
    *   Point `parser.py` to the staging directory.
    *   Set `core_identity.py` parameters (Salary Ceiling = 15,000, Rate = 5%).
*   **Execution:** The script runs automatically (via Cron/Task Scheduler) every night. It processes millions of lines, acting as a "Filter" that separates valid data from corrupted data.

### Step 3: Data Injection (SSO Core)
*   **Valid Data:** Automatically converted to SQL `INSERT` statements and pushed to the **SSO Core Oracle Database**.
*   **Repaired Data:** Flagged with `STATUS='REPAIRED'` and pushed to a specific **"Audit Table"** in the Oracle DB for officers to double-check if needed.
*   **Corrupted Data:** If unrepairable, sent to a **"Reject Log"** for manual review, preventing system crashes.

### Step 4: Monitoring (Dashboard)
*   **Action:** Use the `integrity.py` output to power a Dashboard (PowerBI/Tableau).
*   **Metric:** "Net Recovered Value" (เงินสมทบที่กู้คืนได้) - This is the specific KPI to show the Minister/Board.

## 3. Deployment Checklist

### Hardware Requirements
-   **Server:** Mid-range generic server (32GB RAM, 16 Cores) is sufficient for processing text streams.
-   **OS:** Ubuntu Server or Windows Server.
-   **Network:** Read-only access to Sapiens export share; Write access to SSO Core Oracle DB.

### Security
-   **Isolation:** The AI runs in an isolated environment (Sandbox). It validates data *before* it enters the critical SSO Core ERP, acting as a firewall against bad data.
-   **Privacy:** All Citizen IDs are hashed in logs; only the final database stores real IDs.

## 4. Why This Works?
*   **Low Risk:** We are not rewriting Sapiens (too risky). We are simply "cleaning the output".
*   **Fast:** Python handles text processing much faster than manual key-in.
*   **Audit Trail:** Every change is recorded mathematically, satisfying the State Audit Office (สตง.).
