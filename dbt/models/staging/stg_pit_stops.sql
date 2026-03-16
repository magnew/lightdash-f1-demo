with source as (
    select * from {{ ref('raw_pit_stops') }}
)

select
    pit_stop_id,
    race_id,
    driver_id,
    stop_number,
    lap,
    pit_stop_duration_ms,
    pit_stop_duration_ms / 1000.0 as pit_stop_duration_seconds,
    case
        when pit_stop_duration_ms < 25000 then 'Fast'
        when pit_stop_duration_ms < 30000 then 'Normal'
        when pit_stop_duration_ms < 45000 then 'Slow'
        else 'Disaster'
    end as pit_stop_category
from source
