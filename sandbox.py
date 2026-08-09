import pandas as pd
df = pd.read_parquet(
    "s3://pfd-finance-platform/akahu_api_data/accounts/",
    storage_options={
        "key": "004f8f392d1279f0000000001",
        "secret": "K004lVsOvVA2GgdMBrrDe+JLUUMqz1M",
        "client_kwargs": {"endpoint_url": "https://s3.us-west-004.backblazeb2.com"},
    },
)
df.to_csv("/Users/pfd/Downloads/sandbox2.csv") 