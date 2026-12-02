"""Báo cáo tồn kho cuối ngày của gian hàng Shopee."""


def format_money(amount):
    """Có sẵn: viết số tiền theo kiểu Việt Nam, ví dụ 12340000 thành "12.340.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def is_valid(product):
    """Trả về True nếu sản phẩm hợp lệ: giá là số nguyên lớn hơn 0 (xem đề, mục 2.1)."""
    price = product.get("price")
    return type(price) is int and price > 0


def inventory_summary(products):
    """Trả về dict tóm tắt tồn kho, duyệt list một lượt, bộ nhớ phụ O(1) (xem đề, mục 2.2)."""
    valid = 0
    out_of_stock = 0
    stock_value = 0
    cheapest = None
    priciest = None
    lowest_price = None
    highest_price = None
    skipped = 0

    for product in products:
        if not is_valid(product):
            skipped += 1
            continue

        valid += 1
        price = product["price"]
        stock = product["stock"]
        if stock <= 0:
            out_of_stock += 1
        else:
            stock_value += price * stock

        if lowest_price is None or price < lowest_price:
            lowest_price = price
            cheapest = product["code"]
        if highest_price is None or price > highest_price:
            highest_price = price
            priciest = product["code"]

    return {
        "valid": valid,
        "out_of_stock": out_of_stock,
        "stock_value": stock_value,
        "cheapest": cheapest,
        "priciest": priciest,
        "skipped": skipped,
    }


def restock_list(products, k):
    """Trả về list mã k sản phẩm hợp lệ có tồn kho thấp nhất (xem đề, mục 2.3)."""
    if k <= 0:
        return []

    valid_products = [product for product in products if is_valid(product)]
    valid_products.sort(key=lambda product: product["stock"])
    return [product["code"] for product in valid_products[:k]]


def summary_message(products):
    """Trả về thông báo cuối ngày cho người bán (xem đề, mục 2.4)."""
    summary = inventory_summary(products)
    skipped = summary["skipped"]
    if summary["valid"] == 0:
        return f"Chưa có sản phẩm hợp lệ. Bỏ qua {skipped} dòng lỗi."

    stock_value = format_money(summary["stock_value"])
    return (
        f"{summary['valid']} sản phẩm, {summary['out_of_stock']} hết hàng. "
        f"Giá trị tồn kho: {stock_value}. "
        f"Rẻ nhất: {summary['cheapest']}, đắt nhất: {summary['priciest']}. "
        f"Bỏ qua {skipped} dòng lỗi."
    )


if __name__ == "__main__":
    shop = [
        {"code": "SP01", "price": 259000, "stock": 12},
        {"code": "SP02", "price": 1490000, "stock": 3},
        {"code": "SP03", "price": 99000, "stock": 0},
        {"code": "SP04", "price": 99000, "stock": -2},
        {"code": "SP05", "price": 0, "stock": 40},
        {"code": "SP06", "price": 459000, "stock": 5},
    ]
    print(inventory_summary(shop))
    print(summary_message(shop))
    print("Cần nhập thêm (3 sản phẩm):", restock_list(shop, 3))
    print("Cần nhập thêm (10 sản phẩm):", restock_list(shop, 10))
    print("Thứ tự gốc giữ nguyên:", [p["code"] for p in shop])
    print(summary_message([{"code": "SP09", "price": -5, "stock": 1}]))
    print(summary_message([]))
