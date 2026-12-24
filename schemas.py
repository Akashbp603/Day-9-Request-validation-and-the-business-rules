from pydantic import BaseModel, StrictInt, StrictStr,StrictFloat

class MobileCreateV1(BaseModel):
    mobile_name: StrictStr
    price: StrictFloat
    quantity: StrictInt