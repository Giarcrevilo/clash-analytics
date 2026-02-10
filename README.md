# Clash Analytics - War Participation Tracking

Identifies which clan members consistently use both war attacks to inform CWL roster decisions.

## Problem
Clan leaders need data on who actually attacks in wars vs who just joins for loot.

## Solution  
Python → BigQuery → dbt pipeline calculating missed attacks per war.

## Tech Stack
- Python (API extraction, pandas)
- BigQuery (cloud warehouse)
- dbt (transformations, tests)
- Clash of Clans API

## Key Metric
`clan_missed_attacks = (team_size × 2) - clan_attacks`

## Data
- 44 active clan members
- 120 wars (2020-2021, 2025-2026)
- Data gap: 2022-2024 (API 120-war limit)

## Results
Recent wars show 6-13 missed attacks, indicating participation issues.

## Quick Start
```bash
# Setup
cd dbt_clash_analytics/dbt_clashalytics
source ../venv-dbt/bin/activate

# Load data
dbt seed

# Run models
dbt run

# Run tests  
dbt test
```

## Architecture
```
Clash API → extract_warlog.py → raw_war_log.csv → dbt seed → stg_war_log → BigQuery
```

## Files
- `extract_clan_data.py` - Member roster extraction
- `extract_warlog_exploration.py` - War log extraction  
- `dbt_clashalytics/` - dbt transformations
- `seeds/` - Raw CSV data
