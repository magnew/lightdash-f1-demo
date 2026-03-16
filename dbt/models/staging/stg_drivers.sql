with source as (
    select * from {{ ref('raw_drivers') }}
)

select
    driver_id,
    driver_ref,
    first_name,
    last_name,
    first_name || ' ' || last_name as full_name,
    date_of_birth,
    nationality,
    driver_number,
    constructor_id,
    date_part('year', age(date_of_birth::date)) as age
from source
