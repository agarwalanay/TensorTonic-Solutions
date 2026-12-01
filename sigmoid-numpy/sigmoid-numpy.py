import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    if  x == 0 : 
        return 0.5
    if len(x) == 0 : 
        return 
    x = np.asarray(x,dtype = float)
    res = []
    for i in x : 
        res.append(1/(1+np.exp(-i)))

    return res 
    pass