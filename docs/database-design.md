# MoneyMind — Database Design

**Version:** 0.1.0  
**Status:** Initial design  
**Database:** PostgreSQL

## 1. Design Overview

MoneyMind will use a relational database to organize financial accounts, uploaded documents, transactions, account balances, and investment information.

The database must support multiple financial institutions, different account types, and multiple document formats while maintaining data integrity and traceability.

## 2. Core Database Entities

### 2.1 Institutions

Stores information about financial institutions.

| Column | Type | Description |
|---|---|---|
| institution_id | UUID | Primary key |
| name | VARCHAR | Institution name |
| institution_type | VARCHAR | Bank, brokerage, credit union, etc. |

### 2.2 Accounts

Stores the user's financial accounts.

| Column | Type | Description |
|---|---|---|
| account_id | UUID | Primary key |
| institution_id | UUID | Foreign key to institutions |
| account_name | VARCHAR | User-defined account name |
| account_type | VARCHAR | Checking, savings, HYSA, credit card, 401(k), IRA, HSA, brokerage |
| account_class | VARCHAR | Asset or liability |
| currency | VARCHAR(3) | Default USD |
| is_active | BOOLEAN | Account status |
| created_at | TIMESTAMP | Creation date |

### 2.3 Source Documents

Stores metadata about uploaded financial documents.

| Column | Type | Description |
|---|---|---|
| document_id | UUID | Primary key |
| account_id | UUID | Foreign key to accounts |
| file_name | VARCHAR | Original file name |
| file_type | VARCHAR | PDF, CSV, XLSX |
| file_hash | VARCHAR | Used to identify repeated uploads |
| storage_path | TEXT | Location of stored file |
| uploaded_at | TIMESTAMP | Upload timestamp |

The actual file will be stored outside the relational database. The database stores its metadata and storage location.

### 2.4 Import Batches

Tracks the processing of each uploaded document or import operation.

| Column | Type | Description |
|---|---|---|
| import_batch_id | UUID | Primary key |
| document_id | UUID | Foreign key to source_documents |
| account_id | UUID | Foreign key to accounts |
| import_status | VARCHAR | Pending, processing, review, completed, failed |
| records_extracted | INTEGER | Number of extracted records |
| records_imported | INTEGER | Number of approved records |
| error_message | TEXT | Processing error, if applicable |
| created_at | TIMESTAMP | Import timestamp |

### 2.5 Transactions

Stores normalized financial transactions.

| Column | Type | Description |
|---|---|---|
| transaction_id | UUID | Primary key |
| account_id | UUID | Foreign key to accounts |
| import_batch_id | UUID | Nullable; associated import batch |
| category_id | UUID | Nullable; foreign key to categories |
| transaction_date | DATE | Date of transaction |
| description | TEXT | Original transaction description |
| normalized_description | TEXT | Cleaned description |
| amount | NUMERIC(19,4) | Positive transaction magnitude |
| direction | VARCHAR | Debit or credit relative to account statement |
| transaction_type | VARCHAR | Income, expense, refund, transfer, interest, contribution, etc. |
| review_status | VARCHAR | Pending, approved, rejected |
| created_at | TIMESTAMP | Record creation date |

Transactions entered manually may have no import batch.

### 2.6 Categories

Stores transaction categories.

| Column | Type | Description |
|---|---|---|
| category_id | UUID | Primary key |
| category_name | VARCHAR | Groceries, housing, transportation, etc. |
| category_type | VARCHAR | Income, expense, transfer, investment, etc. |
| parent_category_id | UUID | Optional self-reference for subcategories |

### 2.7 Balance Snapshots

Stores historical account balances.

| Column | Type | Description |
|---|---|---|
| snapshot_id | UUID | Primary key |
| account_id | UUID | Foreign key to accounts |
| balance | NUMERIC(19,4) | Recorded account balance |
| snapshot_date | DATE | Date the balance represents |
| source | VARCHAR | Manual, statement, integration |
| created_at | TIMESTAMP | Record creation date |

Balances are stored as positive magnitudes. The account's asset/liability classification determines how the balance contributes to net worth.

### 2.8 Holdings

Stores manually entered investment holdings.

| Column | Type | Description |
|---|---|---|
| holding_id | UUID | Primary key |
| account_id | UUID | Foreign key to accounts |
| security_name | VARCHAR | Investment name |
| ticker | VARCHAR | Ticker symbol, if available |
| quantity | NUMERIC(19,8) | Number of units held |
| cost_basis | NUMERIC(19,4) | Recorded cost basis |
| updated_at | TIMESTAMP | Last update |

### 2.9 Holding Snapshots

Stores historical investment valuations.

| Column | Type | Description |
|---|---|---|
| holding_snapshot_id | UUID | Primary key |
| holding_id | UUID | Foreign key to holdings |
| valuation_date | DATE | Valuation date |
| market_price | NUMERIC(19,4) | Price per unit |
| market_value | NUMERIC(19,4) | Total holding value |

## 3. Entity Relationships

- One institution can have multiple accounts.
- One account can have multiple source documents.
- One source document can have an import batch.
- One import batch can produce multiple transactions.
- One account can have multiple transactions.
- One category can be assigned to multiple transactions.
- One account can have multiple balance snapshots.
- One investment account can contain multiple holdings.
- One holding can have multiple historical valuation snapshots.

## 4. Important Data Rules

1. All financial amounts must use decimal types, never floating-point types.
2. Each transaction must belong to an account.
3. Imported transactions must retain their import batch and source document traceability.
4. Duplicate document uploads should be detected using file hashes and account association.
5. Transaction-level duplicate detection must consider date, amount, description, and account—not just the file name.
6. Transfers between owned accounts must not count as income or expenses.
7. Credit card payments must not be counted as new expenses.
8. Investment contributions must be distinguished from investment returns.
9. Net worth is calculated using account balance snapshots, not transaction totals.
10. Historical balances and valuations must be preserved rather than overwritten.

## 5. Initial Scope

The initial database will implement all core entities listed above, but investment holdings and holding snapshots will support basic manual entry only.

Advanced portfolio performance, automated market pricing, and bank integrations will be developed later.

## 6. Future Considerations

Potential future entities:
- Users and authentication.
- Financial data connections.
- Import templates and institution-specific parser configurations.
- Transfer matching between accounts.
- Investment transactions and corporate actions.

These will be introduced when required by product functionality.