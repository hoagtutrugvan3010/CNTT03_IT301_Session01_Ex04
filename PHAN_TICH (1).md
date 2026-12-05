# Phân tích lỗi: báo cáo bảng giá

## 1. Dòng lệnh làm đổi thứ tự niêm yết; cách sửa; bộ nhớ phụ
- Là dòng "prices.sort(reverse=True).sort()"
nằm trên list gốc nên khi sắp xếp cả gian hàng bị đổi thứ tự theo
- def top_prices(prices, k):
    ds = prices[:]
    ds.sort(reverse=True)
    ket_qua = ds[:k]
    return ket_qua
- bộ nhớ phụ là O(n)

## 2. Chuyện gì xảy ra với ranked = prices.sort(reverse=True)
- sort() trả về none -> ranked là none, return ranked[:k] báo lỗi, prices thì bị sắp xếp trc khi lỗi xảy ra

## 3. Bản sao trong average_price
- dòng này tạo một list mới có 100000 phần tử

## 4. ZeroDivisionError và cách sửa
- if len(prices) == 0:
        return none

## 5. discounted = prices có tạo list mới không; lệnh làm giảm giá niêm yết
- ko tạo list mới
'discounted[i] = discounted[i] * (100 - percent) // 100'

## 6. Cách viết cheapest_after_discount với bộ nhớ phụ O(1)
- def cheapest_after_discount(prices, percent):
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

## 7. Bảng độ phức tạp sau khi sửa

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `top_prices` |O(n log n) | 	O(n)|
| `average_price` | 	O(n)|O(1) |
| `cheapest_after_discount` | 	O(n)|O(1) |
