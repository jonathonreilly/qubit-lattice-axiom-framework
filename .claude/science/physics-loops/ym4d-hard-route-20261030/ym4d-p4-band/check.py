"""Independent integer checks of plane counts and the constructive schedule."""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def weight(side, indices):
    # Common denominator is 4 * side**2.
    return sum((2 * k - side) ** 2 for k in indices)


def check_regular_meshes():
    for side in range(1, 161):
        for spacing in range(1, side + 1):
            intervals, remainder = divmod(side, spacing)
            if remainder:
                continue
            actual = weight(side, range(spacing, side, spacing))
            expected = spacing**2 * intervals * (intervals - 1) * (intervals - 2)
            require(3 * actual == expected, "regular mesh weight")


def check_delayed_release():
    side, levels = 4096, 5
    denominator = 4 * side**2
    regular = [set(range(2**j, side, 2**j)) for j in range(levels + 1)]
    faces = [plane_set.copy() for plane_set in regular]
    for j in range(levels - 1, 1, -1):
        faces[j].update(faces[j + 1])
        target = 31 * weight(side, faces[j + 1]) + 16 * denominator
        current = 16 * weight(side, faces[j])
        for k in sorted(regular[1] - faces[j]):
            if current >= target:
                break
            faces[j].add(k)
            current += 16 * (2 * k - side) ** 2

    for j, (child, parent) in enumerate(zip(faces, faces[1:])):
        require(regular[j] <= child and parent <= child, "missing or nonnested faces")
        require(all(k % 2 == 0 for k in parent), "adjacent parent faces")
        require(16 * weight(side, child) - 31 * weight(side, parent) >= 16 * denominator,
                "insufficient weight at a release")
    require(all(faces[j] - regular[j] == {2} for j in (2, 3, 4)), "extra plane")


if __name__ == "__main__":
    check_regular_meshes()
    check_delayed_release()
    print("Integer geometry checks passed.")
