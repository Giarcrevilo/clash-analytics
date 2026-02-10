import os
from dotenv import load_dotenv
import requests
import pandas as pd

# Loads the env variables
load_dotenv()

# Load keys and info
API_KEY = os.getenv('COC_API_KEY')
CLAN_TAG = '%CLAN_REDACTED' #Clan tag for me

# Request data from Supercell
response = requests.get(
        f'https://api.clashofclans.com/v1/clans/{CLAN_TAG}',
        headers={'Authorization': f'Bearer {API_KEY}'}
)

if response.status_code != 200:
    print(f"Error: {response.status_code}")
    print(response.json())
    exit(1)

data = response.json()
members = data['memberList']

df = pd.DataFrame(members)

# Flatten nested columns
df['league_name'] = df['league'].apply(lambda x: x.get('name') if isinstance(x, dict) else None)
df['league_tier_name'] = df['leagueTier'].apply(lambda x: x.get('name') if isinstance(x, dict) else None)

df = df.drop(columns=['league', 'leagueTier', 'playerHouse', 'builderBaseLeague'])

df.to_csv('raw_clan_members.csv', index=False)

print(f"Extracted {len(df)} members to raw_clan_members.csv")
