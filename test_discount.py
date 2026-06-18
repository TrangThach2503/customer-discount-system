from discount import calculate_discount

def test_vip_customer():
<<<<<<< HEAD
    assert calculate_discount(60000000, 20000000) == 0.1 

def test_normal_customer():
    assert calculate_discount(30000000, 2000000) == 0

def test_border_customer():
    assert calculate_discount(49000000, 2000000) == 0.1
=======
    # TC01: Khách hàng đã là VIP từ trước (Ví dụ: tổng trước 60M)
    assert calculate_discount(60000000, 20000000) == 0.1

def test_normal_customer():
    # TC02: Khách hàng thông thường (Ví dụ: tổng tích lũy dưới 50M)
    assert calculate_discount(30000000, 20000000) == 0.0

def test_threshold_customer():
    # TC03: Đơn hàng mới giúp khách hàng đạt mốc 50M (Tổng trước 49M + Đơn mới 2M = 51M)
    assert calculate_discount(49000000, 20000000) == 0.1
>>>>>>> 6b5783367c6b2f18096bf50ed26077bae195af7a
