import platform
import sys
import tracemalloc

from ton_kho import inventory_summary, is_valid


def summary_with_list(products):
    valid_products = [product for product in products if is_valid(product)]
    summary = inventory_summary(valid_products)
    summary["skipped"] = len(products) - len(valid_products)
    return summary


def stock_values(products):
    return (
        product["price"] * product["stock"]
        for product in products
        if is_valid(product) and product["stock"] > 0
    )


def total_with_list(products):
    return sum(list(stock_values(products)))


def total_with_generator(products):
    return sum(stock_values(products))


def measure_peak(function, products):
    tracemalloc.start()
    try:
        result = function(products)
        _, peak = tracemalloc.get_traced_memory()
        return result, peak
    finally:
        tracemalloc.stop()


if __name__ == "__main__":
    products = [
        {
            "code": f"SP{i:06d}",
            "price": 0 if i % 10 == 0 else 99_000 + i % 1_000,
            "stock": i % 20 - 2,
        }
        for i in range(200_000)
    ]

    print(f"Python {platform.python_version()} | {platform.platform()}")
    print(f"sys.getsizeof(products): {sys.getsizeof(products):,} byte")

    list_total, list_peak = measure_peak(total_with_list, products)
    generator_total, generator_peak = measure_peak(total_with_generator, products)
    summary, summary_peak = measure_peak(inventory_summary, products)
    filtered_summary, filtered_peak = measure_peak(summary_with_list, products)
    assert summary == filtered_summary
    assert list_total == generator_total == summary["stock_value"]

    print(f"inventory_summary: {summary_peak:,} byte")
    print(f"Tóm tắt qua list sản phẩm hợp lệ: {filtered_peak:,} byte")
    print(f"Tính giá trị tồn kho qua list trung gian: {list_peak:,} byte")
    print(f"Tính giá trị tồn kho qua biểu thức sinh: {generator_peak:,} byte")
    print(f"Giá trị tồn kho chung: {list_total:,} đồng")
