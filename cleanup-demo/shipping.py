import math
import os


def calculate_shipping(order_total,remote_area=False):
    FREE_THRESHOLD=50000
    BASE_FEE=3000
    REMOTE_FEE=3000
    if order_total>=FREE_THRESHOLD:
        fee=0
    else:
        fee=BASE_FEE
    if remote_area:
        fee=fee+REMOTE_FEE
    return fee
