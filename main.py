
from fastapi import FastAPI, HTTPException
from schemas import MobileCreateV1
from rules import validate_mobile_business_rules

app = FastAPI(title="Mobile shop validation system")

@app.post("/mobiles")
def create_mobile(mobile: MobileCreateV1):

    errors = validate_mobile_business_rules(mobile)

    if errors:
        raise HTTPException(
            status_code=400,
            detail=errors
        )
    return {
        "message": "Mobile added successfully",
        "mobile": mobile.model_dump()
    }

@app.get("/")
def home():
    return {"message": "Mobile shop validation ApI"}