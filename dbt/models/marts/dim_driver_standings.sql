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
    ds.best_fastest_lap_ms,
    'https://media.formula1.com/d_driver_fallback_image.png/content/dam/fom-website/drivers/2023Drivers/'
    || case d.full_name
        when 'Max Verstappen' then 'maxver01'
        when 'Sergio Perez' then 'serper01'
        when 'Lewis Hamilton' then 'lewham01'
        when 'George Russell' then 'georus01'
        when 'Charles Leclerc' then 'chalec01'
        when 'Carlos Sainz' then 'carsai01'
        when 'Lando Norris' then 'lannor01'
        when 'Oscar Piastri' then 'oscpia01'
        when 'Fernando Alonso' then 'feralo01'
        when 'Lance Stroll' then 'lanstr01'
        when 'Pierre Gasly' then 'piegas01'
        when 'Esteban Ocon' then 'estoco01'
        when 'Alexander Albon' then 'alealb01'
        when 'Logan Sargeant' then 'logsar01'
        when 'Yuki Tsunoda' then 'yuktsu01'
        when 'Daniel Ricciardo' then 'danric01'
        when 'Valtteri Bottas' then 'valbot01'
        when 'Guanyu Zhou' then 'guazho01'
        when 'Kevin Magnussen' then 'kevmag01'
        when 'Nico Hulkenberg' then 'nichul01'
        else 'unknown'
    end
    || '.png.transform/1col/image.png' as driver_image_url
from driver_stats ds
left join drivers d on ds.driver_id = d.driver_id
left join constructors c on d.constructor_id = c.constructor_id
order by ds.total_points desc
