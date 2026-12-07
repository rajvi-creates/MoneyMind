# MoneyMind — System Architecture

**Version:** 0.1.0  
**Status:** Initial design

## 1. Architecture Overview

MoneyMind will use a modular, layered architecture that separates the user interface, application logic, financial data processing, and database operations.

The application will initially be designed for personal use, with the flexibility to support additional users and financial data sources in the future.

## 2. System Components

| Component | Responsibility |
|---|---|
| Frontend | User interaction, document uploads, dashboards |
| API layer | Handles requests between the frontend and backend |
| Service layer | Account management, transaction processing, financial calculations |
| Ingestion layer | Document parsing, extraction, normalization, and validation |
| Database layer | Persistent storage of financial records |

## 3. Data Ingestion Flow

Uploaded financial documents follow this pipeline:

**Upload → Identify → Extract → Normalize → Validate → Review → Store**

- **Upload:** Receive PDF, CSV, or Excel files.
- **Identify:** Determine file type and supported statement format.
- **Extract:** Read transaction information using the appropriate parser.
- **Normalize:** Convert extracted information into a common transaction format.
- **Validate:** Check required fields, amounts, dates, and potential duplicates.
- **Review:** Allow the user to correct extracted information.
- **Store:** Save approved transactions and import history.

Manual account balances and investment information will enter through separate application workflows.

Scanned documents and OCR will be considered in a later phase.

## 4. Application Modules

- **Account Management:** Financial accounts and institutions.
- **Document Ingestion:** Uploads, parsing, and import tracking.
- **Transaction Management:** Normalization, categorization, and review.
- **Balance Management:** Account balance snapshots.
- **Investment Management:** Holdings and investment valuations.
- **Financial Analytics:** Spending, income, savings, and interest calculations.
- **Net Worth Analytics:** Consolidated assets and liabilities.

## 5. Architectural Principles

1. Keep document parsing independent of financial calculations.
2. Use a standardized transaction format across all institutions.
3. Preserve original source information for traceability.
4. Separate business logic from database operations and UI components.
5. Design modules so new document formats and financial data sources can be added independently.
6. Validate financial data before saving it.

## 6. Future Extensions (not required for MVP)

The architecture should allow future integration of:
- Automatic bank and brokerage data connections.
- OCR for scanned financial statements.
- Advanced investment analytics.
- Multi-user authentication.
- AI-powered financial insights.