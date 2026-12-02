from app.tools.registry import execute_tool


def test_get_order():

    result = execute_tool(
        "get_order",
        {"order_id": "ORD-1024"}
    )

    assert result["success"] is True
    assert result["data"]["product"] == "Gaming Laptop"


def test_invalid_order():

    result = execute_tool(
        "get_order",
        {"order_id": "ORD-9999"}
    )

    assert result["success"] is False


def test_refund_requires_approval():

    result = execute_tool(
        "refund_order",
        {
            "order_id": "ORD-1025",
            "reason": "Customer requested refund"
        }
    )

    assert result["status"] == "awaiting_approval"


def test_refund_with_approval():

    result = execute_tool(
        "refund_order",
        {
            "order_id": "ORD-1025",
            "reason": "Customer requested refund"
        },
        approved=True
    )

    assert result["success"] is True
