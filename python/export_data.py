import os
from pathlib import Path
import tomllib
import pandas as pd
from sqlalchemy import create_engine, text

BASE = Path(__file__).resolve().parent
OUT = BASE / 'data'
secret_file = BASE / '.streamlit' / 'secrets.toml'
settings = tomllib.loads(secret_file.read_text(encoding='utf-8')) if secret_file.exists() else {}
url = os.environ.get('DATABASE_URL') or settings.get('DATABASE_URL')
if not url:
    raise SystemExit('DATABASE_URL missing from environment and .streamlit/secrets.toml')
queries = {
    'fact': 'SELECT * FROM public.vw_fact_sales',
    'product': 'SELECT * FROM public.vw_dim_product',
    'customer': 'SELECT * FROM public.vw_dim_customer',
    'date': 'SELECT * FROM public.vw_dim_date',
    'country': 'SELECT * FROM public.vw_dim_country',
    'cost': '''SELECT UPPER(BTRIM("StockCode")) AS product_key,
                   assumed_unit_cost, "StandardDescription", assumption_basis,
                   cost_model_version FROM public.product_cost_assumptions''',
}
OUT.mkdir(exist_ok=True)
engine = create_engine(url)
try:
    with engine.connect() as conn:
        for name, query in queries.items():
            df = pd.read_sql(text(query), conn)
            path = OUT / f'{name}.parquet'
            df.to_parquet(path, engine='pyarrow', compression='snappy', index=False)
            restored = pd.read_parquet(path)
            pd.testing.assert_frame_equal(df, restored)
            print(f'{path.name}: {len(df):,} rows | {path.stat().st_size / 1024**2:.2f} MB')
finally:
    engine.dispose()
print(f'Export complete: {OUT}')
