import math
import os


def calculate_shipping(order_total,remote_area=False):
    """주문 금액과 도서산간 여부로 배송비를 계산한다."""
    FREE_THRESHOLD=50000
    BASE_FEE=3000
    REMOTE_FEE=3000
    if order_total>=FREE_THRESHOLD:
        shipping_fee=0
    else:
        shipping_fee=BASE_FEE
    if remote_area:
        shipping_fee=shipping_fee+REMOTE_FEE
    return shipping_fee
