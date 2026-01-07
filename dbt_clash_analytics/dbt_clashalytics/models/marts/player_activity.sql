{{ config(materialized='table') }}

with clan_members as (
	select * from {{ ref('stg_clan_members') }}
),

final as (
	select
		player_tag,
		player_name,
		player_role,
		town_hall_level,
		home_village_trophy_count,
		donations_outbound,
		donations_inbound,

		-- Calcs
		case
		when donations_inbound > 0
			then round(cast(donations_outbound as float64) / donations_inbound, 2)
		else null
		end as donation_ratio,

		case
		when player_role = 'leader' then 1
		when player_role = 'coleader' then 2
		when player_role = 'admin' then 3
		when player_role = 'membner' then 4
		end as role_rank

	from clan_members
)

select * from final
order by home_village_trophy_count desc
