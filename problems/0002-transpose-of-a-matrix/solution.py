def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # b = [[] for n in range(len(a[0]))]
    # for i, row in enumerate(a):
    #     for j, num in enumerate(row):
    #         if i == j:
    #             b[j].append(num)
    #             continue
    #         b[j].append(num)
    # return b
    
    return [list(mat) for mat in [*zip(*a)]]