def determine_escalation(row):

    risk = row['RiskSegment']

    priority = row['PriorityLevel']

    anomaly = row.get('Anomaly', 1)


    if (
        risk == "Critical Risk"
        and anomaly == -1
    ):
        return "Fraud Investigation"


    elif (
        risk == "Critical Risk"
        or priority == "Critical Priority"
    ):
        return "Legal Escalation"


    elif risk == "High Risk":
        return "Senior Recovery Team"


    elif priority == "Medium Priority":
        return "Supervisor Monitoring"


    return "Normal Workflow"


def apply_escalation(df):

    df['EscalationDecision'] = df.apply(
        determine_escalation,
        axis=1
    )

    return df