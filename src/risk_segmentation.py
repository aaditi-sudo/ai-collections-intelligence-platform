def assign_risk_segment(probability):

    if probability < 0.3:
        return "Low Risk"

    elif probability < 0.6:
        return "Medium Risk"

    elif probability < 0.8:
        return "High Risk"

    else:
        return "Critical Risk"


def create_risk_segments(df, probabilities):

    df['DefaultProbability'] = probabilities

    df['RiskSegment'] = df[
        'DefaultProbability'
    ].apply(assign_risk_segment)

    return df