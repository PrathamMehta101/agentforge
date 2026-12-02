ORDERS = {
    "ORD-1024": {
        "order_id": "ORD-1024",
        "customer_id": "CUS-001",
        "product": "Gaming Laptop",
        "amount": 85000,
        "status": "shipped",
        "payment_status": "paid",
        "refund_status": "not_requested",
    },
    "ORD-1025": {
        "order_id": "ORD-1025",
        "customer_id": "CUS-002",
        "product": "Wireless Headphones",
        "amount": 12000,
        "status": "delivered",
        "payment_status": "paid",
        "refund_status": "not_requested",
    },
}

CUSTOMERS = {
    "CUS-001": {
        "customer_id": "CUS-001",
        "name": "Rahul Sharma",
        "email": "rahul@example.com",
    },
    "CUS-002": {
        "customer_id": "CUS-002",
        "name": "Priya Mehta",
        "email": "priya@example.com",
    },
}


def get_order(order_id: str) -> dict:
    order = ORDERS.get(order_id)

    if not order:
        return {
            "success": False,
            "error": "Order not found"
        }

    return {
        "success": True,
        "data": order.copy()
    }


def get_customer(customer_id: str) -> dict:
    customer = CUSTOMERS.get(customer_id)

    if not customer:
        return {
            "success": False,
            "error": "Customer not found"
        }

    return {
        "success": True,
        "data": customer.copy()
    }


def refund_order(order_id: str, reason: str) -> dict:
    order = ORDERS.get(order_id)

    if not order:
        return {
            "success": False,
            "error": "Order not found"
        }

    if order["refund_status"] == "processed":
        return {
            "success": False,
            "error": "Refund has already been processed"
        }

    if order["status"] != "delivered":
        return {
            "success": False,
            "error": "Only delivered orders can be refunded"
        }

    # Simulated refund: no actual payment is made.
    order["refund_status"] = "processed"

    return {
        "success": True,
        "message": "Simulated refund processed",
        "order_id": order_id,
        "amount": order["amount"],
        "reason": reason,
    }
