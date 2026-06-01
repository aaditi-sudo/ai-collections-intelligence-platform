from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


def detect_anomalies(df):

    features = df[
        [
            'RevolvingUtilizationOfUnsecuredLines',
            'DebtRatio',
            'MonthlyIncome',
            'WeightedLateScore',
            'TotalLatePayments',
            'age'
        ]
    ]

    scaler = StandardScaler()

    scaled = scaler.fit_transform(features)

    iso = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    anomalies = iso.fit_predict(scaled)

    df['Anomaly'] = anomalies

    return df