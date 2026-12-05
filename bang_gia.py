"""Báo cáo bảng giá của một gian hàng trên Shopee."""


import sys

sys.stdout.reconfigure(encoding="utf-8") 


def top_prices(prices, k):
    # copy ra list khác để không làm hỏng list gốc
    ds = prices[:]
    # sắp xếp list copy từ cao xuống thấp
    ds.sort(reverse=True)
    # lấy k thằng đầu tiên
    ket_qua = ds[:k]
    return ket_qua


def average_price(prices):
    tong = 0
    dem = 0
    for gia in prices:
        tong = tong + gia
        dem = dem + 1

    
    if dem == 0:

        return None
    return tong / dem


def cheapest_after_discount(prices, percent):
    if len(prices) == 0:
        return None
    min_gia = prices[0] * (100 - percent) //100

    i = 1
    while i < len(prices):
        gia_giam = prices[i] * (100 - percent) //100
        if gia_giam < min_gia:
            min_gia = gia_giam

        i = i + 1

    return min_gia


prices = [259000, 99000, 1490000, 459000, 189000]
print("Giá niêm yết:", prices)
print("3 giá cao nhất:", top_prices(prices, 3))
print("Giá niêm yết sau khi lập top:", prices)
print("Giá trung bình:", average_price(prices))
print("Rẻ nhất sau khi giảm 10%:", cheapest_after_discount(prices, 10))
print("Giá niêm yết sau khi tính giảm giá:", prices)
print("Giá trung bình của gian hàng mới:", average_price([]))