{% macro get_use_database_sql(database) %}
    USE [{{ database }}];
{% endmacro %}

{% macro sqlserver__get_use_database_sql(database) %}
    USE [{{ database }}];
{% endmacro %}