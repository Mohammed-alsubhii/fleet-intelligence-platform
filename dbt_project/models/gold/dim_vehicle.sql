{{ config(materialized='table') }}

WITH vehicle_data AS (
    SELECT DISTINCT
        vehicle_id,
        'Truck' AS vehicle_type
    FROM {{ ref('stg_fuel') }}
)

SELECT
    ROW_NUMBER() OVER (ORDER BY vehicle_id) AS vehicle_key,
    vehicle_id,
    vehicle_type
FROM vehicle_data