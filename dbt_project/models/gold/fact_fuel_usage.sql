{{ config(materialized='table') }}

WITH fuel_usage AS (
    SELECT
        f.fuel_date,
        f.liters_consumed,
        f.cost_sar,
        f.distance_km,
        v.vehicle_key,
        s.site_key
    FROM {{ ref('stg_fuel') }} f
    LEFT JOIN {{ ref('dim_vehicle') }} v ON f.vehicle_id = v.vehicle_id
    LEFT JOIN {{ ref('dim_site') }} s ON f.site_name = s.site_name
)

SELECT
    d.date_key,
    f.vehicle_key,
    f.site_key,
    f.liters_consumed,
    f.cost_sar,
    f.distance_km
FROM fuel_usage f
LEFT JOIN {{ ref('dim_date') }} d ON f.fuel_date = d.date_day