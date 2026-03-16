with results as (
    select * from {{ ref('stg_results') }}
),

drivers as (
    select * from {{ ref('stg_drivers') }}
),

constructors as (
    select * from {{ ref('stg_constructors') }}
),

driver_stats as (
    select
        r.driver_id,
        count(*) as races_entered,
        sum(r.points) as total_points,
        sum(case when r.is_winner then 1 else 0 end) as wins,
        sum(case when r.is_podium then 1 else 0 end) as podiums,
        sum(case when r.is_points_finish then 1 else 0 end) as points_finishes,
        sum(case when r.is_dnf then 1 else 0 end) as dnfs,
        sum(case when r.finish_position = 1 then 1 else 0 end) as p1_count,
        sum(case when r.finish_position = 2 then 1 else 0 end) as p2_count,
        sum(case when r.finish_position = 3 then 1 else 0 end) as p3_count,
        round(avg(r.grid_position), 1) as avg_grid_position,
        round(avg(case when r.finish_position is not null then r.finish_position end), 1) as avg_finish_position,
        round(avg(case when r.finish_position is not null then r.grid_position - r.finish_position end), 1) as avg_positions_gained,
        min(r.fastest_lap_time_ms) as best_fastest_lap_ms,
        round(avg(r.points), 1) as avg_points_per_race,
        round(sum(r.points)::numeric / nullif(count(*), 0), 1) as points_per_race,
        round(sum(case when r.is_podium then 1 else 0 end)::numeric * 100 / nullif(count(*), 0), 1) as podium_percentage,
        round(sum(case when r.is_dnf then 1 else 0 end)::numeric * 100 / nullif(count(*), 0), 1) as dnf_percentage
    from results r
    group by r.driver_id
)

select
    ds.driver_id,
    d.full_name as driver_name,
    d.driver_number,
    d.nationality,
    d.date_of_birth,
    d.age,
    c.constructor_name as team,
    c.engine_manufacturer,
    rank() over (order by ds.total_points desc) as championship_position,
    ds.total_points,
    ds.races_entered,
    ds.wins,
    ds.podiums,
    ds.p1_count,
    ds.p2_count,
    ds.p3_count,
    ds.points_finishes,
    ds.dnfs,
    ds.avg_grid_position,
    ds.avg_finish_position,
    ds.avg_positions_gained,
    ds.avg_points_per_race,
    ds.podium_percentage,
    ds.dnf_percentage,
    ds.best_fastest_lap_ms
from driver_stats ds
left join drivers d on ds.driver_id = d.driver_id
left join constructors c on d.constructor_id = c.constructor_id
order by ds.total_points desc
