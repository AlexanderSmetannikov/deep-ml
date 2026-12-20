import torch

def matrix_rank(A: torch.Tensor, tol: float = 1e-10) -> int:
    """
    Compute the rank of a matrix.
    
    Args:
        A: Input matrix of shape (m, n) as a torch.Tensor
        tol: Tolerance for considering values as zero
    
    Returns:
        The rank of the matrix (integer)
    """
    
    if A.ndim != 2:
        raise ValueError("Wanted 2d matrix")
    
    n, m = A.shape
    if n == 0 or m == 0:
        return 0
    
    dtype = A.dtype if A.is_floating_point() else torch.float64
    M = A.to(dtype=dtype).clone()

    max_val = M.abs().max().item()
    if max_val == 0.0:
        return 0

    row = 0
    for col in range(n):
        if row == m:
            break
    
        pivot_offset = torch.argmax(M[row:,col].abs()).item()
        pivot_row = row + pivot_offset

        if M[pivot_row, col].abs().item() <= tol:
            continue

        if pivot_row != row:
            M[[row, pivot_row]] = M[[pivot_row, row]]
        
        if row + 1 < m:
            factors = M[row + 1 :, col] / M[row, col]
            M[row + 1:, col:] -= factors.unsqueeze(1) * M[row, col:].unsqueeze(0)
            M[row + 1:, col] = 0.0
        
        row += 1
    return row