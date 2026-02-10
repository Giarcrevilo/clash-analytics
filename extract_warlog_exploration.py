import os
from dotenv import load_dotenv
import requests
import pandas as pd
from datetime import datetime

# Loads the env variables
load_dotenv()

# Load keys and info
API_KEY = os.getenv('COC_API_KEY')
CLAN_TAG = '%CLAN_REDACTED' #Clan tag for me

# Request data from Supercell
response = requests.get(
        f'https://api.clashofclans.com/v1/clans/{CLAN_TAG}/warlog',
        headers={'Authorization': f'Bearer {API_KEY}'}
)

if response.status_code != 200:
    print(f"Error: {response.status_code}")
    print(response.json())
    exit(1)

data = response.json()
wars = data['items']
print(f"Found {len(wars)} wars")
print(f"\nFirst war structure:")
print(wars[0].keys())

# Flatten war members
war_records = []
for war in wars:
    # Parse date to datetime object for BQ format
    raw_end_time = war.get('endTime', '')

    if raw_end_time:
        dt = datetime.strptime(raw_end_time, '%Y%m%dT%H%M%S.%fZ')
        war_end_date = dt.strftime('%Y-%m-%d %H:%M:%S')
    else:
        war_end_date = None

    war_records.append({
        'war_end_date': war_end_date, 
        'result':  war.get('result'),
        'team_size': war.get('teamSize'),
        'attacks_per_member': war.get('attacksPerMember'),
        'clan_tag': war.get('clan', {}).get('tag'),
        'clan_name': war.get('clan', {}).get('name'),
        'clan_attacks': war.get('clan',{}).get('attacks'),
        'clan_stars': war.get('clan', {}).get('stars'),
        'clan_destruction_pct': war.get('clan', {}).get('destructionPercentage'),
        'opponent_tag': war.get('opponent', {}).get('tag'),
        'opponent_name': war.get('opponent', {}).get('name'),
        'opponent_stars': war.get('opponent', {}).get('stars'),
        'opponent_destruction_pct': war.get('opponent', {}).get('destructionPercentage')
        })

df = pd.DataFrame(war_records)
df.to_csv('raw_war_log.csv', index=False)

print(f"Extracted {len(df)} war participation records")
print(f"\nColumns: {list(df.columns)}")
print(f"\nFirst 5 rows:")
print(df.head())

