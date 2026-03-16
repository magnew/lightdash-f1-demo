with source as (
    select * from {{ ref('raw_constructors') }}
)

select
    constructor_id,
    constructor_ref,
    constructor_name,
    nationality,
    engine_manufacturer
from source
