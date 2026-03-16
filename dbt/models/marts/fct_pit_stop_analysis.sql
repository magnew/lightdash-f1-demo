with pit_stops as (
    select * from {{ ref('stg_pit_stops') }}
),

drivers as (
    select * from {{ ref('stg_drivers') }}
),

constructors as (
    select * from {{ ref('stg_constructors') }}
),

races as (
    select * from {{ ref('stg_races') }}
),

circuits as (
    select * from {{ ref('stg_circuits') }}
)

select
    ps.pit_stop_id,
    ps.race_id,
    r.race_name,
    r.race_date,
    r.round,
    c.circuit_name,
    c.country,
    ps.driver_id,
    d.full_name as driver_name,
    d.driver_number,
    con.constructor_name as team,
    ps.stop_number,
    ps.lap,
    ps.pit_stop_duration_ms,
    ps.pit_stop_duration_seconds,
    ps.pit_stop_category,
    -- Lap percentage (how far into the race was the stop)
    round(ps.lap::numeric * 100 / nullif(r.total_laps, 0), 1) as race_progress_pct

from pit_stops ps
left join races r on ps.race_id = r.race_id
left join circuits c on r.circuit_id = c.circuit_id
left join drivers d on ps.driver_id = d.driver_id
left join constructors con on d.constructor_id = con.constructor_id
