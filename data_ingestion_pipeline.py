import dlt
from dlt.sources.rest_api import rest_api_resources
from dlt.sources.rest_api.typing import RESTAPIConfig


@dlt.source
def nyc_taxi_source():
    """Define the NYC taxi source using dlt's REST API source."""
    config: RESTAPIConfig = {
        "client": {
            "base_url": "https://us-central1-dlthub-analytics.cloudfunctions.net/",
            "paginator": {
                "type": "page_number",
                "base_page": 1,
                "total_path": None,
            },
        },
        "resources": [
            {
                "name": "taxi_data",
                "endpoint": "data_engineering_zoomcamp_api",
            }
        ],
    }

    yield from rest_api_resources(config)


def data_ingestion_pipeline():
    """Initialize and run the dlt pipeline."""
    pipeline = dlt.pipeline(
        pipeline_name="data_ingestion_pipeline",
        destination="duckdb",
        dataset_name="nyc_taxi_data",
    )

    load_info = pipeline.run(nyc_taxi_source(), write_disposition="replace")
    return load_info


if __name__ == "__main__":
    # Run the pipeline and print the load information
    info = data_ingestion_pipeline()
    print(info)
