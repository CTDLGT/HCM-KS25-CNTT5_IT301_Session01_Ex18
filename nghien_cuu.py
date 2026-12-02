import platform
import sys
import tracemalloc

from ton_kho import inventory_summary


def stock_values(products):
    return (
        product["price"] * product["stock"]
        for product in products
        if type(product["price"]) is int and product["price"] > 0 and product["stock"] > 0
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
        {"code": f"SP{i:06d}", "price": 99_000 + i % 1_000, "stock": i % 20 - 2}
        for i in range(200_000)
    ]

    print(f"Python {platform.python_version()} | {platform.platform()}")
    print(f"sys.getsizeof(products): {sys.getsizeof(products):,} byte")

    list_total, list_peak = measure_peak(total_with_list, products)
    generator_total, generator_peak = measure_peak(total_with_generator, products)
    assert list_total == generator_total

    print(f"List trung gian: {list_peak:,} byte")
    print(f"Biểu thức sinh: {generator_peak:,} byte")

    try:
        summary, summary_peak = measure_peak(inventory_summary, products)
    except NotImplementedError:
        print("Chưa đo được inventory_summary: cần hoàn thành hàm trước.")
    else:
        assert summary["stock_value"] == list_total
        print(f"inventory_summary: {summary_peak:,} byte")
