def calculate_discount(total_before, current_order):
    total_accumulated = total_before + current_order
    if total_accumulated >= 50000000:
        return 0.1
    return 0.0