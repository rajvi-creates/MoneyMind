# MoneyMind — Functional & Non-Functional Requirements

**Version:** 0.1.0  
**Status:** Initial requirements  
**Reference:** `product-overview.md`

## 1. Functional Requirements

### FR-01: Financial Account Management
- Create, edit, and delete financial accounts.
- Support checking, savings, HYSA, credit cards, 401(k), IRA, HSA, and brokerage accounts.
- Store institution, account name, account type, currency, and asset/liability classification.

### FR-02: Financial Document Upload
- Accept PDF, CSV, and Excel (.xlsx) files.
- Associate each uploaded document with a financial account.
- Record file type, upload date, source institution, and processing status.
- Reject unsupported or invalid files with clear error messages.

### FR-03: Transaction Extraction
- Extract transaction dates, descriptions, amounts, and available balances from supported PDF statements.
- Read transaction records from CSV and Excel files.
- Support different statement layouts through institution-specific parsing rules.
- Preserve original extracted information for traceability.

### FR-04: Transaction Normalization
- Convert extracted transactions into a standardized internal format.
- Standardize dates, amounts, descriptions, and transaction types.
- Identify income, expenses, refunds, transfers, interest, and investment contributions where possible.

### FR-05: Transaction Review and Categorization
- Display extracted transactions for review before saving.
- Allow users to correct dates, descriptions, amounts, and categories.
- Support manual categorization and recategorization.
- Preserve original extracted values when corrections are made.

### FR-06: Duplicate Detection
- Detect repeated document uploads.
- Identify potentially duplicated transactions.
- Prevent accidental duplicate records when importing the same statement more than once.
- Allow legitimate recurring transactions to remain separate.

### FR-07: Manual Financial Data Entry
- Allow users to enter and update account balances.
- Maintain historical balance snapshots.
- Support manual entry of investment holdings and portfolio valuations.
- Record the date of each balance and valuation.

### FR-08: Financial Analytics
- Calculate monthly income, expenses, and net cash flow.
- Track savings and investment contributions separately.
- Calculate interest earned from recorded interest transactions.
- Exclude internal transfers and credit card settlements from income and expense totals.
- Provide monthly and historical comparisons.

### FR-09: Net Worth Tracking
- Calculate net worth as total assets minus total liabilities.
- Include checking, savings, retirement, and investment account balances.
- Include credit card liabilities.
- Display historical net worth using balance snapshots.

## 2. Non-Functional Requirements

### NFR-01: Accuracy
- Use decimal arithmetic for financial calculations.
- Validate extracted financial values before persistence.
- Ensure financial metrics follow documented calculation rules.

### NFR-02: Data Integrity
- Maintain relationships between accounts, documents, import batches, and transactions.
- Preserve transaction source and import history.
- Prevent duplicate imports and inconsistent records.

### NFR-03: Security and Privacy
- Validate uploaded files and restrict supported file types.
- Never commit financial statements, personal financial records, or credentials to GitHub.
- Protect locally stored financial data.
- Do not store bank-login credentials.

### NFR-04: Reliability
- Failed imports must not leave partially saved or inconsistent financial records.
- Provide meaningful error messages for failed processing and validation.

### NFR-05: Maintainability
- Separate document extraction, normalization, validation, transaction management, and analytics into modular components.
- Support new file formats and institution-specific parsers without redesigning the entire system.

### NFR-06: Usability
- Provide clear import progress and processing status.
- Allow users to review and correct extracted transactions.
- Present financial summaries in an understandable format.

## 3. MVP Acceptance Criteria

The MVP is considered functionally complete when:

- [ ] Users can create and manage multiple financial accounts.
- [ ] Users can upload supported PDF, CSV, and Excel files.
- [ ] Supported PDF statements can be parsed into transaction records.
- [ ] Extracted transactions can be normalized and validated.
- [ ] Users can review and correct transactions before saving.
- [ ] Duplicate documents and transactions can be detected.
- [ ] Users can manually enter account balances and investment information.
- [ ] Monthly income, expenses, and net cash flow can be calculated.
- [ ] Internal transfers and credit card payments are not double-counted as expenses.
- [ ] Net worth can be calculated from account balance snapshots.

**Data entry will initially use document uploads and manual input. Direct bank account connections are not required.**

## 4. Future Development

Future versions may introduce:
- Automatic bank and brokerage integrations (depending on user preferences).
- More advanced investment performance and portfolio analysis.
- Spending insights, forecasting, and anomaly detection.
- Personalized financial recommendations.
- Natural-language financial queries.