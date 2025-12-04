def countInvalidIds1(r):
    ends = r.split("-")

    start = int(ends[0])
    end = int(ends[1])

    sum_invalid_ids = 0

    for i in range(start, end + 1):
        str_rep = str(i)

        if len(str_rep) % 2 != 0:
            continue
        
        first_half = str_rep[0:len(str_rep) // 2]
        second_half = str_rep[len(str_rep) // 2:]

        sum_invalid_ids += i if first_half == second_half else 0
    
    return sum_invalid_ids

def getFactorPairs(n):
    factors = []

    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            factors.append((i, n // i))
    
    return sorted(factors)

def countInvalidIds2(r):
    ends = r.split("-")

    start = int(ends[0])
    end = int(ends[1])

    sum_invalid_ids = 0

    for i in range(start, end + 1):
        str_rep = str(i)

        factor_pairs = getFactorPairs(len(str_rep))

        for f1, f2 in factor_pairs:
            if (f2 > 1 and f2 * str_rep[0:f1] == str_rep) or (f1 > 1 and f1 * str_rep[0:f2] == str_rep):
                sum_invalid_ids += i
                break
    
    return sum_invalid_ids

def problem1():

    sum_invalid_ids = 0
    
    with open("day2input.txt", "r") as file:
        line = file.readline()

        ranges = line.split(",")

        for r in ranges:
            sum_invalid_ids += countInvalidIds1(r)

    return sum_invalid_ids

def problem2():

    sum_invalid_ids = 0
    
    with open("day2input.txt", "r") as file:
        line = file.readline()

        ranges = line.split(",")

        for r in ranges:
            sum_invalid_ids += countInvalidIds2(r)

    return sum_invalid_ids

if __name__ == "__main__":
    print(problem1())
    print(problem2())