with source as (
    select * from {{ ref('raw_races') }}
)

select
    race_id,
    season,
    round,
    circuit_id,
    race_name,
    race_date::date as race_date,
    total_laps
from source
