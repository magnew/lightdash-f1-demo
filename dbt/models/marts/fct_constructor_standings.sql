with results as (
    select * from {{ ref('stg_results') }}
),

constructors as (
    select * from {{ ref('stg_constructors') }}
),

constructor_stats as (
    select
        r.constructor_id,
        count(distinct r.race_id) as races_entered,
        sum(r.points) as total_points,
        sum(case when r.is_winner then 1 else 0 end) as wins,
        sum(case when r.is_podium then 1 else 0 end) as podiums,
        sum(case when r.finish_position = 1 then 1 else 0 end) as one_two_finishes,
        sum(case when r.is_dnf then 1 else 0 end) as dnfs,
        round(avg(case when r.finish_position is not null then r.finish_position end), 1) as avg_finish_position,
        round(avg(r.grid_position), 1) as avg_grid_position,
        min(r.fastest_lap_time_ms) as best_fastest_lap_ms,
        round(sum(r.points)::numeric / nullif(count(distinct r.race_id), 0), 1) as points_per_race,
        round(sum(case when r.is_podium then 1 else 0 end)::numeric * 100 / nullif(count(*), 0), 1) as podium_rate,
        round(sum(case when r.is_dnf then 1 else 0 end)::numeric * 100 / nullif(count(*), 0), 1) as dnf_rate
    from results r
    group by r.constructor_id
)

select
    cs.constructor_id,
    c.constructor_name,
    c.nationality,
    c.engine_manufacturer,
    rank() over (order by cs.total_points desc) as championship_position,
    cs.total_points,
    cs.races_entered,
    cs.wins,
    cs.podiums,
    cs.dnfs,
    cs.avg_finish_position,
    cs.avg_grid_position,
    cs.points_per_race,
    cs.podium_rate,
    cs.dnf_rate,
    cs.best_fastest_lap_ms
from constructor_stats cs
left join constructors c on cs.constructor_id = c.constructor_id
order by cs.total_points desc
