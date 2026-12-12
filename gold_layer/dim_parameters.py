dimensions = [
    {
        "key_cols" : "['flight_id']",
        "cdc_col" : 'modified_date',
        "back_date" : "",
        "catalog" : "flights",
        "src_schema" : "silver",
        "trg_schema" : "gold",
        "src_obj" : "slv_flights",
        "trg_obj" : "dim_flights",
        "surrogate_key" : "dim_flight_key"

    },
    {
        "key_cols" : "['airport_id']",
        "cdc_col" : 'modified_date',
        "back_date" : "",
        "catalog" : "flights",
        "src_schema" : "silver",
        "trg_schema" : "gold",
        "src_obj" : "slv_airports",
        "trg_obj" : "dim_airports",
        "surrogate_key" : "dim_airport_key"

    },
    {
        "key_cols" : "['passenger_id']",
        "cdc_col" : 'modified_date',
        "back_date" : "",
        "catalog" : "flights",
        "src_schema" : "silver",
        "trg_schema" : "gold",
        "src_obj" : "slv_passengers",
        "trg_obj" : "dim_passengers",
        "surrogate_key" : "dim_passenger_key"

    }
]

dbutils.jobs.taskValues.set(key= "table", value= dimensions)