
def assign_agent(row):
    if row.get('Anomaly', 1) == -1:
        return "Manual Investigation Team"

    risk = row['RiskSegment']

    anomaly = row.get('Anomaly', 1)


    if risk == "Low Risk":
        return "Digital Reminder Bot"


    elif risk == "Medium Risk":
        return "Junior Collection Agent"


    elif risk == "High Risk":
        return "Senior Collection Specialist"


    elif risk == "Critical Risk":

        if anomaly == -1:
            return "Fraud Investigation Team"

        return "Legal Recovery Team"


    return "Manual Review Team"


def allocate_agents(df):

    df['AssignedAgent'] = df.apply(
        assign_agent,
        axis=1
    )

    return df