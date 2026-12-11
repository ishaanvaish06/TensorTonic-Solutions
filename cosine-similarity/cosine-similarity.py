import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    f=np.dot(a,b)
    Na=np.linalg.norm(a)
    Nb=np.linalg.norm(b)

    if Na==0.0 or Nb==0.0:
        return 0.0

    return f/(Na*Nb)
    pass