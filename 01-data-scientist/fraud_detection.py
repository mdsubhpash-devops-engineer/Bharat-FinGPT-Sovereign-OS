import pandas as pd
import numpy as np
def detect_fraud(df):
    df['is_duplicate'] = df.duplicated(subset=['farmer_id','amount','date'], keep=False)
    mean_amt = df['amount'].mean()
    std_amt = df['amount'].std()
    df['is_anomaly'] = df['amount'] > (mean_amt + 3 * std_amt)
    df['risk_score'] = np.where(df['is_duplicate'], 'High', np.where(df['is_anomaly'], 'Medium', 'Low'))
    return df
if __name__ == '__main__':
    data = pd.DataFrame({'farmer_id':['F1','F1','F2'], 'amount':[50000,50000,200000], 'date':['2026-01-01','2026-01-01','2026-01-02']})
    print(detect_fraud(data))
