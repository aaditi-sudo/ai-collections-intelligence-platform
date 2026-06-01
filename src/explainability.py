import shap
import pandas as pd


def get_shap_values(model, X_train, X_sample):

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(X_sample)

    return explainer, shap_values


def explain_customer(model, X_train, X_sample, row_index):

    explainer = shap.TreeExplainer(model)

    shap_values = explainer.shap_values(X_sample)

    feature_names = X_sample.columns

    explanation = pd.DataFrame({
        "Feature": feature_names,
        "Contribution": shap_values[row_index]
    })

    explanation = explanation.reindex(
        explanation["Contribution"]
        .abs()
        .sort_values(ascending=False)
        .index
    )

    return explanation