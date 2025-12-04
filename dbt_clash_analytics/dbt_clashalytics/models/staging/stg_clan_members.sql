with

source as (
	select * from {{ source('clash', 'raw_clan_members') }}
),

renamed as (
	select
		tag as player_tag,
		name as player_name,
		role as player_role,
		townHallLevel as town_hall_level,
		explevel as experience_level,
		trophies as home_village_trophy_count,
		builderBaseTrophies as builder_base_trophies,
		clanRank as clan_rank,
		previousClanRank as previous_clan_rank,
		donations as donations_outbound,
		donationsReceived as donations_inbound,
		league_name,
		league_tier_name
	from source
)

select * from renamed
