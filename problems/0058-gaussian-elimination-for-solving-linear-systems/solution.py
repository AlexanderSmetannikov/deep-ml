import torch

def gaussian_elimination(A: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.

    :param A: Coefficient matrix (torch.Tensor)
    :param b: Right-hand side vector (torch.Tensor)
    :return: Solution vector x (torch.Tensor)
    """
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("Non quadratic matrix")

    n = A.shape[0]
    squeeze_b = b.ndim == 1
    if squeeze_b:
        b = b.unsqueeze(1) #(n,) -> (n,1)
    
    if b.ndim != 2 or b.shape[0] != n:
        raise ValueError("Non suitable size of b")
    

    dtype = torch.promote_types(A.dtype, b.dtype)
    if not dtype.is_floating_point:
        dtype = torch.float64
    
    M = torch.cat(
        [A.to(dtype=dtype), b.to(device=A.device, dtype=dtype)],
        dim = 1,
    )

    for k in range(n):
        pivot_offset = torch.argmax(M[k:, k].abs()).item()
        pivot_row = k + pivot_offset

        if M[pivot_row, k].abs().item() == 0:
            raise ValueError("Matrix vyrozhdena")
        
        if pivot_row != k:
            M[[k, pivot_row]] = M[[pivot_row, k]]
        
        if k + 1 < n:
            factors = M[k+1 :, k] / M[k, k]
            M[k + 1 :, k:] -= factors.unsqueeze(1) * M[k, k:].unsqueeze(0)
            M[k + 1 :, k] = 0.0
    
    U = M[:, :n]
    rhs = M[:, n:]
    x = torch.zeros_like(rhs)

    for i in range(n - 1, -1, -1):
        known_sum = U[i, i+1 : ] @ x[i+1 :] if i + 1 < n else 0.0
        x[i] = (rhs[i] - known_sum) / U[i,i]

    return x.squeeze(1) if squeeze_b else x