from collections import Counter
import numpy as np
from scipy import stats

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    n=np.array(x)
    d={}
    d['mean']=np.mean(n)
    d['median']=np.median(n)
    d['mode']=stats.mode(n, keepdims=False).mode
    return d

    pass