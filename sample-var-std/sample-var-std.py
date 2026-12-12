import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    f=np.array(x)
    n=f-np.mean(f)
    ans=np.sum(n**2)/(len(f)-1)
    a=ans**(0.5)
    dic={"variance":ans,"standard_deviation":a}
    return dic
    pass