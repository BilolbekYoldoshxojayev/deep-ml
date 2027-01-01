def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    
     #[1, 2]
     #[3, 4]
     #[5, 6]
     
    d1 = len(a) #3
    d2 = len(a[0]) #2
    ans = []
    for in1 in range(d2):
        tmp = []
        for in2 in range(d1):
            tmp.append(a[in2][in1]) #13
        ans.append(tmp)

    return ans