import torch

def is_linearly_independent(vectors: list[list[float]]) -> bool:
    """
    Check if a set of vectors is linearly independent.
    
    Args:
        vectors: List of vectors, where each vector is a list of floats.
                 All vectors must have the same dimension.
        
    Returns:
        True if vectors are linearly independent, False otherwise.
    """
    # Your code here
    if len(vectors) == 0:
        return True
    
    k, d = len(vectors), len(vectors[0])
    if k > d:
        return False

    A = torch.tensor(vectors, dtype = torch.float64)
    return int(torch.linalg.matrix_rank(A).item()) == k