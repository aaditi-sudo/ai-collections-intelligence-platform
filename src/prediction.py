from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from xgboost import XGBClassifier


def prepare_data(df):

    X = df.drop('SeriousDlqin2yrs', axis=1)

    y = df['SeriousDlqin2yrs']

    return X, y


def split_data(X, y):

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test


def train_model(X_train, y_train):

    model = XGBClassifier(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.05,
        scale_pos_weight=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    return model


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    print(classification_report(y_test, predictions))


def predict_probabilities(model, X_test):

    probabilities = model.predict_proba(X_test)[:,1]

    return probabilities