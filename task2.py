import random

# Function returns a list of specified quantity of random numbers
# from min to max included in range [1:1000].
# If arguments are not valid returns an empty list.
def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
    type_check = isinstance(min, bool) or isinstance(max, bool) or isinstance(quantity, bool)
    if type_check:
        print(f'Function call (min={min}, max={max}, quantity={quantity}):')
        print('Arguments of this function must be integer.')
        return []
    type_check = isinstance(min, int) and isinstance(max, int) and isinstance(quantity, int)
    if not type_check:
        print(f'Function call (min={min}, max={max}, quantity={quantity}):')
        print('Arguments of this function must be integer.')
        return []
    value_check = 1 <= min <= (1000 - quantity)
    if not value_check:
        print(f'Function call (min={min}, max={max}, quantity={quantity}):')
        print('Argument "min" must be in range 1:(1000-"quantity").')
        return []
    value_check = (quantity) <= max <= 1000
    if not value_check:
        print(f'Function call (min={min}, max={max}, quantity={quantity}):')
        print('Argument "max" must be in range ("quantity"):1000.')
        return []
    value_check = max - min >= (quantity-1)
    if not value_check:
        print(f'Function call (min={min}, max={max}, quantity={quantity}):')
        print('Difference between "max" and "min" must fit "quantity".')
        return []
    numbers_ticket = []
    while not len(numbers_ticket) == quantity:
        random_number = random.randint(min,max)
        if random_number in numbers_ticket:
            continue
        numbers_ticket.append(random_number)
    numbers_ticket.sort()
    return numbers_ticket
