with results as (
    select * from {{ ref('stg_results') }}
),

drivers as (
    select * from {{ ref('stg_drivers') }}
),

constructors as (
    select * from {{ ref('stg_constructors') }}
),

circuits as (
    select * from {{ ref('stg_circuits') }}
),

races as (
    select * from {{ ref('stg_races') }}
),

qualifying as (
    select * from {{ ref('stg_qualifying') }}
),

pit_stops_agg as (
    select
        race_id,
        driver_id,
        count(*) as num_pit_stops,
        sum(pit_stop_duration_ms) as total_pit_time_ms,
        min(pit_stop_duration_ms) as fastest_pit_stop_ms,
        max(pit_stop_duration_ms) as slowest_pit_stop_ms
    from {{ ref('stg_pit_stops') }}
    group by 1, 2
)

select
    results.result_id,
    -- Race info
    races.race_id,
    races.season,
    races.round,
    races.race_name,
    races.race_date,
    races.total_laps,
    -- Circuit info
    circuits.circuit_id,
    circuits.circuit_name,
    circuits.city,
    circuits.country,
    circuits.latitude,
    circuits.longitude,
    circuits.circuit_length_km,
    circuits.circuit_type,
    -- Driver info
    drivers.driver_id,
    drivers.full_name as driver_name,
    drivers.nationality as driver_nationality,
    drivers.driver_number,
    drivers.age as driver_age,
    -- Constructor info
    constructors.constructor_id,
    constructors.constructor_name,
    constructors.nationality as constructor_nationality,
    constructors.engine_manufacturer,
    -- Result info
    results.grid_position,
    results.finish_position,
    results.points,
    results.status,
    results.laps_completed,
    results.fastest_lap_time_ms,
    results.fastest_lap_time_formatted,
    results.gap_to_leader_ms,
    results.gap_display,
    results.is_winner,
    results.is_podium,
    results.is_points_finish,
    results.is_dnf,
    -- Positions gained/lost
    case
        when results.finish_position is not null then
            results.grid_position - results.finish_position
        else null
    end as positions_gained,
    -- Qualifying info
    qualifying.q1_time_ms,
    qualifying.q2_time_ms,
    qualifying.q3_time_ms,
    qualifying.best_qualifying_time_ms,
    qualifying.eliminated_in as qualifying_session,
    -- Pit stop info
    coalesce(pit_stops_agg.num_pit_stops, 0) as num_pit_stops,
    pit_stops_agg.total_pit_time_ms,
    pit_stops_agg.fastest_pit_stop_ms,
    pit_stops_agg.slowest_pit_stop_ms,
    -- Race distance
    results.laps_completed * circuits.circuit_length_km as distance_completed_km

from results
left join races on results.race_id = races.race_id
left join circuits on races.circuit_id = circuits.circuit_id
left join drivers on results.driver_id = drivers.driver_id
left join constructors on results.constructor_id = constructors.constructor_id
left join qualifying on results.race_id = qualifying.race_id and results.driver_id = qualifying.driver_id
left join pit_stops_agg on results.race_id = pit_stops_agg.race_id and results.driver_id = pit_stops_agg.driver_id
