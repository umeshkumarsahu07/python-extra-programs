# convert mixed type series to datetime and filter invalid dates

import pandas as pd
s=pd.Series(['2023-01-01','not a date','2024-05-10'])
dt_s=pd.to_datetime(s,errors='coerce')
# invalid values --> converted to NaT

valid_dates=dt_s.dropna()
print(valid_dates)