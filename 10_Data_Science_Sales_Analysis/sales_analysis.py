
# Sample sales analysis using pandas (synthetic data)
import pandas as pd
df = pd.DataFrame({
    'date': pd.date_range('2025-01-01', periods=12, freq='M'),
    'store': ['A','B','C']*4,
    'sales': [100,200,150,120,230,180,140,210,190,160,220,200]
})
print(df.groupby('store')['sales'].sum())
