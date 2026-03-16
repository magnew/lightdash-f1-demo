with source as (
    select * from {{ ref('raw_results') }}
)

select
    result_id,
    race_id,
    driver_id,
    constructor_id,
    grid_position,
    finish_position,
    points,
    status,
    laps_completed,
    fastest_lap_time_ms,
    case when fastest_lap_time_ms is not null then
        (fastest_lap_time_ms / 60000)::int || ':' ||
        lpad(((fastest_lap_time_ms % 60000) / 1000)::int::text, 2, '0') || '.' ||
        lpad((fastest_lap_time_ms % 1000)::int::text, 3, '0')
    end as fastest_lap_time_formatted,
    gap_to_leader_ms,
    case
        when gap_to_leader_ms = 0 then 'Winner'
        when gap_to_leader_ms is not null then
            '+' || (gap_to_leader_ms / 1000.0)::numeric(10,3)::text || 's'
        else status
    end as gap_display,
    case when finish_position = 1 then true else false end as is_winner,
    case when finish_position <= 3 then true else false end as is_podium,
    case when finish_position <= 10 then true else false end as is_points_finish,
    case when status != 'Finished' and status not like '+%' then true else false end as is_dnf
from source
