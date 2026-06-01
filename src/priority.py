def calculate_priority_score(row):

    score = 0


    # default probability contribution
    score += row['DefaultProbability'] * 50


    # late payment contribution
    score += row['WeightedLateScore'] * 2


    # debt stress contribution
    score += row['DebtRatio'] * 10


    # anomaly contribution
    if row.get('Anomaly', 1) == -1:
        score += 50


    return score


def assign_priority_level(score):

    if score < 30:
        return "Low Priority"

    elif score < 60:
        return "Medium Priority"

    elif score < 100:
        return "High Priority"

    else:
        return "Critical Priority"


def apply_priority_scoring(df):

    df['PriorityScore'] = df.apply(
        calculate_priority_score,
        axis=1
    )

    df['PriorityLevel'] = df[
        'PriorityScore'
    ].apply(assign_priority_level)

    return df