"""Exact counts for symmetric rank-threshold graphs."""

from collections import Counter
from fractions import Fraction
from math import comb, prod


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def border_counts(size, field_size):
    counts = [1]
    for dimension in range(size):
        following = [0] * (dimension + 2)
        for rank, count in enumerate(counts):
            image = field_size**rank
            following[rank] += count * image
            following[rank + 1] += count * (field_size - 1) * image
            if rank < dimension:
                following[rank + 2] += count * field_size * (field_size**dimension - image)
        counts = following
    return counts


def schmidt_counts(size, field_size):
    counts = [1]
    for rank in range(1, size + 1):
        half = rank // 2
        ratio = Fraction(
            prod(field_size**size - field_size**index for index in range(rank)),
            prod(field_size**(2 * half) - field_size**(2 * index) for index in range(half)),
        )
        count = ratio / field_size**half if rank % 2 else ratio * field_size**half
        require(count.denominator == 1, "Rank count must be integral")
        counts.append(count.numerator)
    return counts


def reduced_polynomial(size, half_exponent):
    counts = [Counter({0: 1})] + [Counter() for _ in range(4)]
    for dimension in range(size):
        following = [Counter() for _ in range(5)]
        for rank in range(min(dimension, 4) + 1):
            transitions = [(rank, rank, 1)]
            if rank + 1 <= 4:
                transitions.extend([(rank + 1, rank + 1, 1), (rank + 1, rank, -1)])
            if rank + 2 <= 4:
                transitions.extend([(rank + 2, dimension + 1, 1), (rank + 2, rank + 1, -1)])
            for target_rank, shift, sign in transitions:
                for power, coefficient in counts[rank].items():
                    quotient, remainder = divmod(power + shift, half_exponent)
                    orientation = -1 if quotient % 2 else 1
                    following[target_rank][remainder] += sign * orientation * coefficient
        counts = following
    return tuple(int(power == 0) - sum(row[power] for row in counts)
                 for power in range(half_exponent))


def fixed_binary_rank_histogram():
    permutation = (1, 2, 0, 4, 5, 3, 6)

    def orbit_key(row, column):
        pairs = []
        for _ in range(3):
            pairs.append(tuple(sorted((row, column))))
            row, column = permutation[row], permutation[column]
        return min(pairs)

    keys = sorted({orbit_key(row, column) for row in range(7) for column in range(7)})
    require(len(keys) == 10, "Expected ten coordinate orbits")
    indices = [[keys.index(orbit_key(row, column)) for column in range(7)] for row in range(7)]
    histogram = Counter()
    for mask in range(1 << len(keys)):
        rows = [sum(((mask >> index) & 1) << column for column, index in enumerate(row))
                for row in indices]
        kernel_size = sum(all((row & vector).bit_count() % 2 == 0 for row in rows)
                          for vector in range(128))
        require(kernel_size > 0 and kernel_size & (kernel_size - 1) == 0, "Binary kernel size")
        histogram[7 - (kernel_size.bit_length() - 1)] += 1
    return histogram


def main():
    expected = {
        7: (0, 4, -2, 2, -4, 0, -4),
        8: (0, 2, -2, 0, -4, 0, -4, 0, -4),
    }
    small_residues = {7: (83, 1184, 15474), 8: (191, 9872, 244714)}
    binary_valencies = {7: 262802624, 8: 68626760384}
    field_sizes = (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27, 32)
    for size in (7, 8):
        half_exponent = len(expected[size])
        coefficients = reduced_polynomial(size, half_exponent)
        require(coefficients == expected[size], "Remainder polynomial")
        print(f"m={size}: remainder coefficients in ascending degree = {coefficients}")
        for field_size in field_sizes:
            counts = border_counts(size, field_size)
            require(counts == schmidt_counts(size, field_size), "Schmidt Proposition 2.4 rank totals")
            require(sum(counts) == field_size**(size * (size + 1) // 2), "Total matrix count")
            valency = sum(counts[5:])
            modulus = field_size**half_exponent + 1
            residue = valency % modulus
            polynomial = sum(coefficient * field_size**power for power, coefficient in enumerate(coefficients))
            require(residue != 0 and residue == polynomial % modulus, "Nonzero residue")
            if field_size <= 4:
                require(residue == small_residues[size][field_size - 2], "Small-field residue")
                print(f"  q={field_size}: valency={valency}, modulus={modulus}, residue={residue}")
            if field_size == 2:
                require(valency == binary_valencies[size], "Binary valency")
    histogram = fixed_binary_rank_histogram()
    fixed_neighbors = sum(histogram[rank] for rank in range(5, 8))
    require(sum(histogram.values()) == 1024 and fixed_neighbors == 770, "Fixed binary counts")
    require(fixed_neighbors % 3 == binary_valencies[7] % 3 == 2, "Binary witness modulo 3")
    print(f"Fixed binary 7-by-7 matrices by rank 0 to 7: {[histogram[rank] for rank in range(8)]}")
    print(f"Fixed binary neighbors: {fixed_neighbors}; degree modulo 3: 2")
    print("For each dimension, the full rank counts agree with Schmidt's valencies at q="
          + ",".join(map(str, field_sizes)) + ".")
    for parameter in range(1, 9):
        alternating_sum = sum(comb(2 * parameter, index) * (-2)**index
                              for index in range(1, parameter + 1))
        require(alternating_sum * (-1)**parameter > 0, "Alternating-sum sign")
        for dimension in (4 * parameter - 1, 4 * parameter):
            threshold = 2 * parameter + 1
            for field_size in field_sizes:
                valency = sum(border_counts(dimension, field_size)[threshold:])
                require((valency + alternating_sum) % (field_size + 1) == 0,
                        "Paired dimension-class congruence")
                if not parameter % 2 and alternating_sum % (field_size + 1):
                    square_order = field_size**(dimension * (dimension + 1) // 4)
                    require(valency % (square_order - 1) != 0, "Valency obstruction")
    print(f"The dimension-class congruence agrees with bordering counts for k=1 through 8 "
          f"in both dimensions at all {len(field_sizes)} listed field sizes.")


if __name__ == "__main__":
    main()
