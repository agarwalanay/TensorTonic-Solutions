import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    arr = np.asarray(matrix,dtype = float)
    ord_map = {'l1':1 , 'l2':2 , 'max':np.inf}

    if norm_type not in ord_map : 
        raise ValueError(f"Unsupported norm_type: {norm_type}")
    if axis is None : 
        norms = np.linalg.norm(arr.ravel() , ord = ord_map[norm_type])

    else : 
        norms = np.linalg.norm(arr,ord = ord_map[norm_type] , axis = axis , keepdims = True)

    return np.divide(arr,norms,out = np.zeros_like(arr) , where = norms > 0 )
    
    pass