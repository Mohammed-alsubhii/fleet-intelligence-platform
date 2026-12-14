{{ config(materialized='table') }}

WITH source AS (
    SELECT * FROM {{ source('bronze', 'fuel_raw') }}
),

renamed AS (
    SELECT
        CAST(fuel_date AS DATE) AS fuel_date,
        UPPER(TRIM(site_name)) AS site_name,
        vehicle_id,
        CAST(liters_consumed AS DECIMAL(10,2)) AS liters_consumed,
        CAST(cost_sar AS DECIMAL(10,2)) AS cost_sar,
        CAST(distance_km AS DECIMAL(10,2)) AS distance_km,
        _loaded_at
    FROM source
    WHERE liters_consumed > 0
      AND cost_sar > 0
)

SELECT * FROM renamed