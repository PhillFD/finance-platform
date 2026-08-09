import dlt
from dlt.sources.rest_api import rest_api_source

source = rest_api_source({
    "client": {
        "base_url": "https://api.akahu.io/v1",
        "auth": {
            "type": "bearer",
            "token": dlt.secrets["sources.rest_api.client.auth.token"],
        },
        "headers": {
            "X-Akahu-Id": dlt.secrets["akahu_app_id"],
        },
        "paginator": {
            "type": "json_link",
            "next_url_path": "paging.next",
        },
    },
    "resources": ["accounts", "transactions"],
})

pipeline = dlt.pipeline(
    pipeline_name="ingest_akahu_api",
    destination="filesystem",
    dataset_name="akahu_api_data",
)

load_info = pipeline.run(source, loader_file_format="parquet")

# print load info and posts table as data frame
print(load_info)
print(pipeline.dataset().transactions.df())