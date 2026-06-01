def create_total_late_payments(df):
    df['TotalLatePayments'] = (df['NumberOfTimes90DaysLate'] + df['NumberOfTime30-59DaysPastDueNotWorse'] +df['NumberOfTime60-89DaysPastDueNotWorse'])
    return df
def create_weighted_late_score(df):
    df['WeightedLateScore'] = (df['NumberOfTimes90DaysLate'] * 3 +df['NumberOfTime60-89DaysPastDueNotWorse'] * 2 +df['NumberOfTime30-59DaysPastDueNotWorse'])
    return df
def create_income_per_dependent(df):
    df['IncomePerDependent'] = (df['MonthlyIncome'] /(df['NumberOfDependents'] + 1))
    return df

def create_credit_stress_index(df):
    df['CreditStressIndex'] = (df['RevolvingUtilizationOfUnsecuredLines'] *df['DebtRatio'])
    return df