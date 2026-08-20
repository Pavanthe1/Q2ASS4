from devorder import process_order

passed = 0
failed = 0


def test_case(name, actual, expected):

    global passed, failed

    if actual == expected:
        print(name + " : PASSED")
        passed += 1
    else:
        print(name + " : FAILED")
        print("Expected:", expected)
        print("Actual:", actual)
        failed += 1


def create_product(product_id, category, quantity, price, stock):
    return [{
        "id": product_id,
        "category": category,
        "quantity": quantity,
        "price": price,
        "stock": stock
    }]


print("========================================")
print("       E-COMMERCE ORDER QA TEST")
print("========================================")


test_case(
    "1. Single Product",
    process_order(create_product("P101", "Electronics", 1, 500, 10))["status"],
    "ORDER SUCCESS"
)


test_case(
    "2. Multiple Products",
    process_order([
        {"id": "P101", "category": "Electronics", "quantity": 1, "price": 500, "stock": 10},
        {"id": "P102", "category": "Books", "quantity": 2, "price": 200, "stock": 10}
    ])["status"],
    "ORDER SUCCESS"
)


test_case(
    "3. Zero Quantity",
    process_order(create_product("P103", "Clothing", 0, 500, 10))["status"],
    "INVALID QUANTITY"
)


test_case(
    "4. Negative Quantity",
    process_order(create_product("P104", "Clothing", -2, 500, 10))["status"],
    "INVALID QUANTITY"
)


test_case(
    "5. Out Of Stock",
    process_order(create_product("P105", "Electronics", 10, 500, 5))["status"],
    "OUT OF STOCK"
)


test_case(
    "6. Invalid Product ID",
    process_order(create_product("", "Electronics", 1, 500, 10))["status"],
    "INVALID PRODUCT"
)


test_case(
    "7. Invalid Category",
    process_order(create_product("P107", "Unknown", 1, 500, 10))["status"],
    "INVALID PRODUCT"
)


test_case(
    "8. Invalid Coupon",
    process_order(
        create_product("P108", "Electronics", 1, 500, 10),
        "INVALID"
    )["status"],
    "INVALID COUPON"
)


test_case(
    "9. Valid SAVE10 Coupon",
    process_order(
        create_product("P109", "Electronics", 2, 500, 10),
        "SAVE10"
    )["status"],
    "ORDER SUCCESS"
)


test_case(
    "10. Valid SAVE20 Coupon",
    process_order(
        create_product("P110", "Books", 2, 500, 10),
        "SAVE20"
    )["status"],
    "ORDER SUCCESS"
)


test_case(
    "11. Maximum Discount Limit",
    process_order(
        create_product("P111", "Clothing", 10, 100, 20),
        "SAVE20"
    )["total_discount"] <= 300,
    True
)


test_case(
    "12. Tax Calculation",
    process_order(
        create_product("P112", "Grocery", 2, 500, 10)
    )["gst"] > 0,
    True
)


test_case(
    "13. Free Shipping",
    process_order(
        create_product("P113", "Electronics", 3, 500, 10)
    )["shipping_charge"],
    0
)


test_case(
    "14. Paid Shipping",
    process_order(
        create_product("P114", "Books", 1, 200, 10)
    )["shipping_charge"],
    100
)


test_case(
    "15. Bulk Order Discount",
    process_order(
        create_product("P115", "Electronics", 10, 100, 20)
    )["bulk_discount"] > 0,
    True
)


test_case(
    "16. Quantity Below Bulk Limit",
    process_order(
        create_product("P116", "Electronics", 9, 100, 20)
    )["bulk_discount"],
    0
)


test_case(
    "17. Negative Price",
    process_order(
        create_product("P117", "Books", 1, -100, 10)
    )["status"],
    "INVALID PRICE"
)


test_case(
    "18. Zero Price",
    process_order(
        create_product("P118", "Books", 1, 0, 10)
    )["status"],
    "INVALID PRICE"
)


test_case(
    "19. Multiple Category Products",
    process_order([
        {"id": "P119", "category": "Electronics", "quantity": 2, "price": 500, "stock": 10},
        {"id": "P120", "category": "Clothing", "quantity": 3, "price": 300, "stock": 10},
        {"id": "P121", "category": "Books", "quantity": 2, "price": 200, "stock": 10}
    ])["status"],
    "ORDER SUCCESS"
)


test_case(
    "20. Exact Stock Quantity",
    process_order(
        create_product("P122", "Grocery", 5, 200, 5)
    )["status"],
    "ORDER SUCCESS"
)


print()
print("========================================")
print("              QA SUMMARY")
print("========================================")
print("Total Tests:", passed + failed)
print("Passed:", passed)
print("Failed:", failed)


if failed == 0:
    print("ALL QA TESTS PASSED")
else:
    print("QA TESTS FAILED")
    exit(1)