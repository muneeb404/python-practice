# BASIC EXAMPLE OF PARTIAL FUNCTION

from functools import partial

def power(base, exponent):
    return base ** exponent

# instead of writing this everywhere:
power(2, 10)
power(2, 20)
power(2, 30)

# you create a specialized version once:
power_of_two = partial(power, 2)

power_of_two(10)  # 2**10 = 1024
power_of_two(20)  # 2**20 = 1048576


# Positional vs keyword freezing
# You can freeze arguments positionally or by keyword

def power(base, exponent):
    return base ** exponent

# freeze positionally -> fills base, exponent still needed
square_pos = partial(power, 2)
square_pos(3)  # 2**3 = 8, the 3 fills 'exponent'

# freeze by keyword -> fills exponent, base still needed
square_kw = partial(power, exponent=2)
square_kw(5)  # 5**2 = 25, the 5 fills 'base'
square_kw(base=5)  # also works


# ANOTHER EXAMPLE 

def connect(host, port, timeout=30, retries=3):
    return f"connecting to {host}:{port} timeout={timeout} retries={retries}"

db_connect = partial(connect, "db.internal", 5432, retries=5)

print(db_connect())              # timeout=30, retries=5
print(db_connect(timeout=10))    # override timeout at call time