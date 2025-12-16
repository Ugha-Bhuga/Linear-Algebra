from sys import float_info

def dot_product(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))  # To calculate dot product

def vector_subtract(v1, v2):
    return [a - b for a, b in zip(v1, v2)]  # To subtract vectors

def scalar_multiply(scalar, vector):
    return [scalar * v for v in vector]  # Scalar multiplication

def vector_norm(vector):
    return sum(x ** 2 for x in vector) ** 0.5  # To calculate vector norm

def normalize(vector):  # Normalization process
    norm = vector_norm(vector)
    if norm < float_info.epsilon:  # Check for numerical instability using machine epsilon
        return [0 for _ in vector]  # Return a zero vector if the norm is too small
    return [x / norm for x in vector]

def gram_schmidt(vectors):  # Gram-Schmidt process
    orthonormal_vectors = []

    for i, v in enumerate(vectors):
        print(f"Processing vector {i + 1}: {v}")
        orthogonal_component = v[:]

        for u in orthonormal_vectors:
            # Apply the projection with division by the squared norm of u
            projection = scalar_multiply(dot_product(v, u) / dot_product(u, u), u)
            orthogonal_component = vector_subtract(orthogonal_component, projection)

        norm = vector_norm(orthogonal_component)
        if norm >= float_info.epsilon:  # Use machine epsilon to check for near-zero norms
            orthonormal_vector = normalize(orthogonal_component)
            orthonormal_vectors.append(orthonormal_vector)
        else:
            print("  Skipping vector due to near-zero norm.")

    return orthonormal_vectors

def is_orthogonal(vectors):  # Orthogonal verification
    for i in range(len(vectors)):
        for j in range(i + 1, len(vectors)):
            dot = dot_product(vectors[i], vectors[j])
            print(f"Checking dot product of v{i + 1} and v{j + 1}: {dot}")
            if abs(dot) >= float_info.epsilon:  # Use absolute value for comparison
                return False
    return True

def is_orthonormal(vectors):  # Orthonormal verification
    for i, v in enumerate(vectors):
        norm = vector_norm(v)
        print(f"Checking norm of v{i + 1}: {norm}")
        if abs(norm - 1) >= float_info.epsilon:  # Check if the norm is close to 1
            return False
    return True

if __name__ == "__main__":
    print("Enter the vectors (e.g., 1,2,3 for each vector):")
    v1 = list(map(float, input("Enter v1: ").split(",")))
    v2 = list(map(float, input("Enter v2: ").split(",")))
    v3 = list(map(float, input("Enter v3: ").split(",")))

    vectors = [v1, v2, v3]

    print("\nInput vectors:")  # Print original vectors
    for i, v in enumerate(vectors, start=1):
        print(f"v{i}: {v}")

    print("\nChecking orthogonality of the original vectors...")  # Check orthogonality
    orthogonal_check = is_orthogonal(vectors)
    print(f"Original vectors are orthogonal: {'Yes' if orthogonal_check else 'No'}")

    if orthogonal_check:
        # If vectors are orthogonal, skip Gram-Schmidt and just normalize
        print("\nVectors are orthogonal, skipping Gram-Schmidt and proceeding to normalization...")
        orthonormal_vectors = [normalize(v) for v in vectors]
    else:
        # Apply Gram-Schmidt if the vectors are not orthogonal
        print("\nApplying Gram-Schmidt process...")
        orthonormal_vectors = gram_schmidt(vectors)

    print("\nChecking orthogonality again with the u vectors...")  # Check orthogonality of processed vectors
    orthogonal_check_u = is_orthogonal(orthonormal_vectors)
    print(f"Orthonormalized vectors are orthogonal: {'Yes' if orthogonal_check_u else 'No'}")

    print("\nChecking orthonormality of the u vectors...")  # Check orthonormality (norm should be 1)
    orthonormal_check = is_orthonormal(orthonormal_vectors)
    print(f"Orthonormalized vectors are orthonormal: {'Yes' if orthonormal_check else 'No'}")

    print("\nOrthonormalized vectors:")  # Print processed vectors
    for i, v in enumerate(orthonormal_vectors, start=1):
        print(f"u{i}: {v}")

    print("\nResults:")
    print(f"Are the original vectors orthogonal? {'Yes' if orthogonal_check else 'No'}")
    print(f"Are the original vectors orthonormal? {'Yes' if orthonormal_check else 'No'}")
1