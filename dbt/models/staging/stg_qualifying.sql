with source as (
    select * from {{ ref('raw_qualifying') }}
)

select
    qualifying_id,
    race_id,
    driver_id,
    q1_time_ms,
    q2_time_ms,
    q3_time_ms,
    grid_position,
    case
        when q3_time_ms is not null then 'Q3'
        when q2_time_ms is not null then 'Q2'
        else 'Q1'
    end as eliminated_in,
    coalesce(q3_time_ms, q2_time_ms, q1_time_ms) as best_qualifying_time_ms
from source
