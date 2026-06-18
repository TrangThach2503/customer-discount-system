def calculate_discount(previous_total, current_order):
    new_total = previous_total + current_order
    
    if new_total >= 50000000:
        return 0.1
    else:
        return 0