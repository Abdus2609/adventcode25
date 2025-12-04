def movePos(curr_pos, direction, magnitude):

    if direction == "L":
        magnitude = -magnitude

    return (curr_pos + magnitude + 100) % 100

def movePos2(curr_pos, direction, magnitude):
    
    passed_zero = 0

    for _ in range(magnitude):        
        if direction == "L":
            curr_pos = (curr_pos - 1 + 100) % 100
        else:
            curr_pos = (curr_pos + 1) % 100
        
        if curr_pos == 0:
            passed_zero += 1

    return curr_pos, passed_zero

def problem1():
    num_zeros = 0
    curr_pos = 50

    with open("day1input1.txt", "r") as file:
        lines = file.readlines()

        for line in lines:
            direction = line[0]
            magnitude = int(line[1:])

            curr_pos = movePos(curr_pos, direction, magnitude)

            if curr_pos == 0:
                num_zeros += 1

    return num_zeros

def problem2():
    num_zeros = 0
    curr_pos = 50

    with open("day1input1.txt", "r") as file:
        lines = file.readlines()

        for line in lines:
            direction = line[0]
            magnitude = int(line[1:])

            curr_pos, passed_zero = movePos2(curr_pos, direction, magnitude)

            num_zeros += passed_zero

    return num_zeros

if __name__ == "__main__":
    print(problem1())
    print(problem2())