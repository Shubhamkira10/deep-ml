import torch

def orthogonal_projection(v: torch.Tensor, L: torch.Tensor) -> torch.Tensor:
    """
    Compute the orthogonal projection of vector v onto line L using PyTorch.

    :param v: The vector to be projected (torch.Tensor)
    :param L: The line vector defining the direction of projection (torch.Tensor)
    :return: torch.Tensor representing the projection of v onto L, rounded to 3 decimal places
    """
    upp = torch.dot(v,L)
    down = torch.dot(L,L)

    projection = (upp/down) * L

    return torch.round(projection * 1000) / 1000