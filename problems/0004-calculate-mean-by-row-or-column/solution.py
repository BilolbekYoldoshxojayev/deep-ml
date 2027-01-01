def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []

    d1 = len(matrix)
    d2 = len(matrix[0])
    if mode == 'column':
        for i2 in range(d2):
            tmp = 0
            for i1 in range(d1):
                tmp+=matrix[i1][i2]
            means.append((float)(tmp/len(matrix)))
    else:
        for x in matrix:
            tmp = 0
            for y in x:
                tmp+=y
            means.append((float)(tmp/len(matrix[0])))
    return means