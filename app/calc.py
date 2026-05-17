import app
import math

class InvalidPermissions(Exception):
    pass


class Calculator:
    def add(self, x, y):
        self.check_types(x, y)
        return x + y

    def substract(self, x, y):
        self.check_types(x, y)
        return x - y

    def multiply(self, x, y):
        if not app.util.validate_permissions(f"{x} * {y}", "user1"):
            raise InvalidPermissions('User has no permissions')

        self.check_types(x, y)
        return x * y

    def divide(self, x, y):
        self.check_types(x, y)
        if y == 0:
            raise TypeError("Division by zero is not possible")

        return x / y

    def power(self, x, y):
        self.check_types(x, y)
        return x ** y
    
    def square_root(self, x):
        self.check_type(x)
        if x < 0:
            raise TypeError("Cannot calculate square root of a negative number")
        return math.sqrt(x)
        
    def log10(self, x):
        self.check_type(x)
        if x <= 0:
            raise TypeError("Cannot calculate logarithm of non-positive numbers")
        return math.log10(x)

    def check_types(self, x, y):
        self.check_type(x) or self.check_type(y)
    
    def check_type(self, x):
        if not isinstance(x, (int, float)):
            raise TypeError(f"Parameter {x} must be a number finite and not NaN")
        if isinstance(x, bool):
            raise TypeError(f"Parameter {x} cannot be a boolean")
        if math.isnan(x):
            raise TypeError(f"Parameter {x} cannot be NaN")
        if not math.isfinite(x):
            raise TypeError(f"Parameter {x} cannot be infinite")
        
if __name__ == "__main__":  # pragma: no cover
    calc = Calculator()
    result = calc.add(2, 2)
    print(result)
