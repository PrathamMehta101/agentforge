from pydantic import BaseModel, Field


class GetOrderInput(BaseModel):
    order_id: str = Field(
        min_length=3,
        max_length=50,
        description="Unique order identifier"
    )


class GetCustomerInput(BaseModel):
    customer_id: str = Field(
        min_length=3,
        max_length=50,
        description="Unique customer identifier"
    )


class RefundOrderInput(BaseModel):
    order_id: str = Field(
        min_length=3,
        max_length=50
    )

    reason: str = Field(
        min_length=5,
        max_length=500
    )
