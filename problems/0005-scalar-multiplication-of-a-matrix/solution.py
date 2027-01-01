def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    for x in matrix:
        for i in range(len(x)):
            x[i]*=scalar
    return matrix