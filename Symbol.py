def is_balanced(alpha):
    leftList = ["{", "(", "[", "<"]
    rightList = ["}", ")", "]", ">"]

    if isinstance(alpha, list):
        alpha = "".join(alpha)

    left_count = 0
    right_count = 0

    for char in alpha:
        if char in leftList:
            left_count += 1
        elif char in rightList:
            right_count += 1

    return left_count == right_count
     
