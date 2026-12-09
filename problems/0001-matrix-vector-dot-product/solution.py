def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    dot_product = []
    if len(a) != len(b):
        return -1
    for row in a:
        row_total = 0
        for column, scalar in zip(row,b):
            row_total += column * scalar
        dot_product.append(row_total)
    return dot_product
