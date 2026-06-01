def recommend_strategy(row):

    risk = row['RiskSegment']

    anomaly = row.get('Anomaly', 1)


    if risk == "Low Risk":
        return "Send SMS Reminder"


    elif risk == "Medium Risk":
        return "Automated Collection Call"


    elif risk == "High Risk":
        return "Assign Senior Collection Agent"


    elif risk == "Critical Risk":

        if anomaly == -1:
            return "Escalate For Manual Investigation"

        return "Legal / Recovery Team"


    return "Review Required"


def apply_strategy(df):

    df['CollectionStrategy'] = df.apply(
        recommend_strategy,
        axis=1
    )

    return df