import math
import pandas as pd
import time
import yfinance as yf

from itertools import islice
from tqdm import tqdm

def find_yf_ticker(isin):
    search = yf.Search(isin, max_results=20)

    return [
        {
            "ticker": q.get("symbol"),
            "name": q.get("shortname"),
            "exchange": q.get("exchange")
        }
        for q in search.quotes
        if q.get("quoteType") == "ETF"
    ]

df = pd.read_csv('danimoth_dataset_copy.csv')
print(df.head())

# for etf in islice(df.itertuples(), 2):
for i, etf in enumerate(tqdm(df.itertuples(), total = len(df))):
    print("\n" + etf.isin)
    if (not hasattr(etf, "yf_ticker")) or (etf.yf_ticker == "nan"):
        start_time = time.time()
        ticker = find_yf_ticker(etf.isin)
        time_ellapsed = time.time() - start_time
        # print(time_ellapsed)
        if len(ticker) > 0:
            # print(ticker)
            df.at[etf.Index, 'yf_ticker'] = ticker[0]["ticker"]
            df.at[etf.Index, 'yf_name'] = ticker[0]["name"]
            df.at[etf.Index, 'yf_exchange'] = ticker[0]["exchange"]
        time.sleep(5 * time_ellapsed)
    if i % 10 == 0:
        df.to_csv('danimoth_dataset_copy.csv', index=False)

print(df.head())
