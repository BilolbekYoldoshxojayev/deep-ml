def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    eigenvalues = []
    trace = matrix[0][0]+matrix[-1][-1]
    determinant = matrix[0][0]*matrix[-1][-1]-matrix[0][1]*matrix[-1][0]
    disc = trace**2-4.0*determinant
    eigenvalues.append((trace+disc**0.5)/2.0)
    eigenvalues.append((trace-disc**0.5)/2.0)
    return eigenvalues