# Model Decisitions

## Applications table

|Column            | Type                     |
|------------------|--------------------------|
| id               | uuid         - PK        |
| title            | varchar(50)  - NOT NULL  |
| description      | text         - NULLABLE  |
| company          | varchar(50)  - NOT NULL  |
| status           | varchar(20)  - NOT NULL  |
| application_link | varchar(255) - NULLABLE  |
| created_at       | timestampz    - NOT NULL |

### Table rules

- status must be between: **saved (DEFAULT)** , **applied** , **rejected** 
, **interview**, **offer**, **accepted**
- created_at DEFAULT NOW()
- **rejected** and **accepted** are the final statuses, that's why it can't return from this status 

## Status records table

|Column               | Type                                      |
|---------------------|-------------------------------------------|
| id                  | uuid         - PK                         |
| application_id      | uuid         - FK NN (applications table) |
| status              | varchar(20)  - NOT NULL                   |
| created_at          | timestampz   - NOT NULL                   |

### Table rules

- DELETE ON CASCADE
- created_at DEFAULT NOW()

### Status flow

| From | Can change to |
|---|---|
| `saved` | `applied`, `interview` |
| `applied` | `interview`, `rejected` |
| `interview` | `accepted`, `rejected` |
| `accepted` | none (final) |
| `rejected` | none (final) |

- `saved` → `interview`: a recruiter contacted me first.

```mermaid
stateDiagram-v2
    [*] --> saved
    saved --> applied
    saved --> interview
    applied --> interview
    applied --> rejected
    interview --> accepted
    interview --> rejected
    accepted --> [*]
    rejected --> [*]
```