"""Ridge, Random Forest, XGBoost and the two MLPs (settings in config.json)."""

import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.neural_network import MLPRegressor

CONVENTIONAL_MODELS = ["Ridge", "RF", "XGBoost", "MLP 64-8-64", "MLP 64x64"]


def make_model(name, s, seed):
    if name == "Ridge":
        return Ridge(alpha=s["ridge"]["alpha"], random_state=seed)
    if name == "RF":
        rf = s["random_forest"]
        return RandomForestRegressor(n_estimators=rf["n_estimators"], max_depth=rf["max_depth"],
                                     min_samples_leaf=rf["min_samples_leaf"], random_state=seed, n_jobs=-1)
    if name == "XGBoost":
        # fixed number of rounds, no early stopping
        xg = s["xgboost"]
        return xgb.XGBRegressor(n_estimators=xg["n_estimators"], learning_rate=xg["learning_rate"],
                                max_depth=xg["max_depth"], subsample=xg["subsample"], random_state=seed, n_jobs=-1)
    mlp = s["mlp_64_8_64"] if name == "MLP 64-8-64" else s["mlp_64x64"]
    return MLPRegressor(hidden_layer_sizes=tuple(mlp["hidden_layer_sizes"]), activation=mlp["activation"],
                        solver=mlp["solver"], max_iter=mlp["max_iter"], random_state=seed)


def fit(model, X, y):
    if isinstance(model, xgb.XGBRegressor):
        return model.fit(X, y, verbose=False)
    return model.fit(X, y)
