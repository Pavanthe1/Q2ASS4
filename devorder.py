def process_order(products, coupon_code="NONE"):
    
    valid_categories = {
        "electronics": 10,
        "clothing": 15,
        "grocery": 5,
        "books": 8
    }

    valid_coupons = {
        "SAVE10": 10,
        "SAVE20": 20,
        "NONE": 0
    }

    subtotal = 0
    category_discount = 0
    bulk_discount = 0

    for product in products:

        product_id = product["id"]
        category = product["category"].lower()
        quantity = product["quantity"]
        unit_price = product["price"]
        stock = product["stock"]

        if product_id == "":
            return {"status": "INVALID PRODUCT"}

        if quantity <= 0:
            return {"status": "INVALID QUANTITY"}

        if unit_price <= 0:
            return {"status": "INVALID PRICE"}

        if quantity > stock:
            return {"status": "OUT OF STOCK"}

        if category not in valid_categories:
            return {"status": "INVALID PRODUCT"}

        product_total = quantity * unit_price
        subtotal += product_total

        discount_rate = valid_categories[category]
        category_discount += product_total * discount_rate / 100

        if quantity >= 10:
            bulk_discount += product_total * 5 / 100

    if coupon_code not in valid_coupons:
        return {"status": "INVALID COUPON"}

    coupon_discount = subtotal * valid_coupons[coupon_code] / 100

    total_discount = category_discount + coupon_discount + bulk_discount

    maximum_discount = subtotal * 30 / 100

    if total_discount > maximum_discount:
        total_discount = maximum_discount

    taxable_amount = subtotal - total_discount

    gst = taxable_amount * 18 / 100

    if taxable_amount >= 1000:
        shipping_charge = 0
    else:
        shipping_charge = 100

    final_amount = taxable_amount + gst + shipping_charge

    result = {
        "status": "ORDER SUCCESS",
        "subtotal": round(subtotal, 2),
        "category_discount": round(category_discount, 2),
        "coupon_discount": round(coupon_discount, 2),
        "bulk_discount": round(bulk_discount, 2),
        "total_discount": round(total_discount, 2),
        "gst": round(gst, 2),
        "shipping_charge": round(shipping_charge, 2),
        "final_amount": round(final_amount, 2)
    }

    print()
    print("========== ORDER PROCESSING RESULT ==========")
    print("Order Status:", result["status"])
    print("Subtotal:", result["subtotal"])
    print("Category Discount:", result["category_discount"])
    print("Coupon Discount:", result["coupon_discount"])
    print("Bulk Discount:", result["bulk_discount"])
    print("Total Discount:", result["total_discount"])
    print("GST:", result["gst"])
    print("Shipping Charge:", result["shipping_charge"])
    print("Final Amount:", result["final_amount"])

    return result


if __name__ == "__main__":

    products = [
        {
            "id": "P101",
            "category": "Electronics",
            "quantity": 2,
            "price": 500,
            "stock": 20
        },
        {
            "id": "P102",
            "category": "Books",
            "quantity": 3,
            "price": 200,
            "stock": 15
        }
    ]

    process_order(products, "SAVE10")