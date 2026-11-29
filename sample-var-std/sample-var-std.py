import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    center = x - np.mean(x)
    var = np.sum(center**2)/(len(x) - 1)
    std = np.sqrt(var)
    return {"variance":float(var),"standard_deviation":float(std)}