from dataclasses import dataclass
from typing import Callable, Type

from pydantic import BaseModel, ValidationError

from app.tools.schemas import (
    GetOrderInput,
    GetCustomerInput,
    RefundOrderInput,
)

from app.tools.business_tools import (
    get_order,
    get_customer,
    refund_order,
)


@dataclass
class ToolDefinition:
    name: str
    description: str
    schema: Type[BaseModel]
    function: Callable
    requires_approval: bool = False


TOOL_REGISTRY = {
    
    "get_order": ToolDefinition(
        name="get_order",
        description="Retrieve an order using its order ID",
        schema=GetOrderInput,
        function=get_order,
    ),

    "get_customer": ToolDefinition(
        name="get_customer",
        description="Retrieve customer information",
        schema=GetCustomerInput,
        function=get_customer,
    ),

    "refund_order": ToolDefinition(
        name="refund_order",
        description="Process a simulated refund for a delivered order",
        schema=RefundOrderInput,
        function=refund_order,
        requires_approval=True,
    ),

}


def execute_tool(
    tool_name: str,
    tool_input: dict,
    approved: bool = False,
):

    tool = TOOL_REGISTRY.get(tool_name)

    if not tool:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}"
        }

    if tool.requires_approval and not approved:
        return {
            "success": False,
            "status": "awaiting_approval",
            "error": "Human approval required"
        }

    try:
        validated_input = tool.schema.model_validate(tool_input)

        result = tool.function(**validated_input.model_dump())

        return {
            **result,
            "tool_name": tool_name,
            "status": "completed" if result.get("success") else "failed",
        }

    except ValidationError as error:
        return {
            "success": False,
            "status": "failed",
            "error": error.errors(include_input=False),
        }

    except Exception:
        return {
            "success": False,
            "status": "failed",
            "error": "Tool execution failed unexpectedly",
        }
