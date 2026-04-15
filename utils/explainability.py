# utils/explainability.py

import shap
import numpy as np


# ---------------- SENSOR EXPLAIN ----------------
def sensor_explain(model, features):

    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(features)

    feature_names = [
        "Air Temperature",
        "Process Temperature",
        "Rotational Speed",
        "Torque",
        "Tool Wear"
    ]

    # Handle multi-class output
    if isinstance(shap_values, list):
        values = shap_values[1]   # take one class (can be improved later)
    else:
        values = shap_values

    values = np.array(values).flatten()

    contributions = {}

    for i, f in enumerate(feature_names):
        contributions[f] = round(float(values[i]), 3)

    # Sort by importance
    contributions = dict(
        sorted(contributions.items(), key=lambda x: abs(x[1]), reverse=True)
    )

    return contributions


# ---------------- IMAGE EXPLAIN ----------------
def image_explain(image_result):

    if image_result == "FAILURE":
        return "Crack detected on machine surface (high risk)"

    elif image_result == "WARNING":
        return "Rust detected on machine surface (moderate risk)"

    else:
        return "No visible damage detected"


# ---------------- LOG EXPLAIN ----------------
def log_explain(log_result):

    if log_result == "FAILURE":
        return "Critical error found in system logs"

    elif log_result == "WARNING":
        return "Warning message detected in logs"

    else:
        return "No critical log messages detected"