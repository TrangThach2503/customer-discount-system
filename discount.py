<<<<<<< HEAD
def calculate_discount(previous_total, current_order):
    new_total = previous_total + current_order
    
    if new_total >= 50000000:
        return 0.1
    else:
        return 0
=======
def calculate_discount(total_before, current_order):
    total_accumulated = total_before + current_order
    if total_accumulated >= 50000000:
        return 0.1
    return 0.0
>>>>>>> 6b5783367c6b2f18096bf50ed26077bae195af7a
