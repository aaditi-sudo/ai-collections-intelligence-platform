from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def create_customer_clusters(df, n_clusters=4):

    features = df[
        [
            'age',
            'MonthlyIncome',
            'DebtRatio',
            'WeightedLateScore',
            'TotalLatePayments'
        ]
    ]

    scaler = StandardScaler()

    scaled_features = scaler.fit_transform(features)

    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    clusters = kmeans.fit_predict(
        scaled_features
    )

    df['CustomerCluster'] = clusters

    return df, kmeans