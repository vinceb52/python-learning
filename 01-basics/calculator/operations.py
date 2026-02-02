def sum(left_param, right_param):
    return left_param + right_param     

def subtract(left_param, right_param):
    return left_param - right_param

def multiply(left_param, right_param):
    return left_param * right_param

def divide(left_param, right_param):
    try:
        return left_param / right_param
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")