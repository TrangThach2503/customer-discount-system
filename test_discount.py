from discount import calculate_discount

def test_vip_customer():
    assert calculate_discount(60000000, 20000000) == 0.1 

def test_normal_customer():
    assert calculate_discount(30000000, 2000000) == 0

def test_border_customer():
    assert calculate_discount(49000000, 2000000) == 0.1