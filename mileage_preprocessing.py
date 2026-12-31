
from sklearn.base import BaseEstimator, TransformerMixin

class MileageImputer(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        used = X[X['type'] == 'Б/у']

        self.year_medians = (
            used.groupby('car_age')['mileage'].median()
        )

        self.global_median = used['mileage'].median()

        return self

    def transform(self, X):
        X = X.copy()

        X['mileage'] = X['mileage'].astype(float)

        X['mileage'] = (
            X['mileage']
            .fillna(X['car_age'].map(self.year_medians))
            .fillna(self.global_median)
        )

        X['mileage_per_year'] = (
            X['mileage'] /
            X['car_age'].clip(lower=1)
        )

        return X
