with source as (
    select * from {{ ref('raw_circuits') }}
)

select
    circuit_id,
    circuit_ref,
    circuit_name,
    city,
    country,
    latitude,
    longitude,
    circuit_length_km,
    circuit_type
from source
