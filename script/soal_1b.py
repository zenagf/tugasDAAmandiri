def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


if __name__ == "__main__":
    P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
    Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
    KP, KQ = 56, 15
    print("Indeks mulai dari 0")
    print(f"P, KP = {KP} -> {interpolation_search(P, KP)}")
    print(f"Q, KQ = {KQ} -> {interpolation_search(Q, KQ)}")
    print(f"P, K = 55 -> {interpolation_search(P, 55)}")
