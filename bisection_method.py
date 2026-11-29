def square_root_bisection(number, tolerance=0.01, iterations=5):
    if number < 0:
        raise ValueError(
            "Square root of negative number is not defined in real numbers"
        )
    elif number == 1 or number == 0:
        print(f"The square root of {number} is {number}")
        return number
    else:
        higher = max(1, number)
        lower = 0
        mid = (higher + lower) / 2
        max_iterations = iterations
        while higher - lower > tolerance and iterations > 0:
            if mid * mid < number:
                lower = mid
                mid = (higher + lower) / 2
            else:
                higher = mid
                mid = (higher + lower) / 2
            iterations -= 1
        if higher - lower > tolerance:
            print(f"Failed to converge within {max_iterations} iterations")
            return None

        print(f"The square root of {number} is approximately {mid}")
        return mid


"""
Raise a ValueError with the message Square root of negative number is not defined in real numbers if the number passed to the function is negative.
For numbers 0 and 1, print the message: The square root of [number] is [number] and return the number itself as the square root.
For any other positive number, print the approximate square root with the message: The square root of [square_target] is approximately [root] and return the computed root value.
If no value meets the tolerance condition, print a failure message: Failed to converge within [maximum] iterations and return None.
"""
