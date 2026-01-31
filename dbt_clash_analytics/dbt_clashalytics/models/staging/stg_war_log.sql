with source as (
	select * from {{ source('clash', 'raw_war_log') }}
),

renamed as (
	select
		war_end_date,
		result,
		team_size,
		attacks_per_member,
		(team_size * attacks_per_member) - clan_attacks as clan_missed_attacks,
		clan_tag,
		clan_name,
		clan_attacks,
		clan_stars,
		clan_destruction_pct,
		opponent_tag,
		opponent_name,
		opponent_stars,
		opponent_destruction_pct
	from source
)

select * from renamed
