# utils/fusion.py

def fuse_results(sensor_pred, image_pred, log_pred):
    """
    Fuse sensor + image + log predictions into final result
    All inputs must be: NORMAL / WARNING / FAILURE
    """

    votes = [sensor_pred, image_pred, log_pred]

    # 🔴 Rule 1: If any FAILURE → FAILURE
    if "FAILURE" in votes:
        return "FAILURE"

    # 🟡 Rule 2: If any WARNING → WARNING
    elif "WARNING" in votes:
        return "WARNING"

    # 🟢 Rule 3: Otherwise NORMAL
    else:
        return "NORMAL"