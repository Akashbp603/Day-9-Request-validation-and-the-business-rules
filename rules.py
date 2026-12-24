def validate_mobile_business_rules(mobile):
    errors = []

    if not mobile.mobile_name.strip():
        errors.append("Mobile name cannot be empty.")

    if mobile.price <= 0:
        errors.append("price must be greater than zero")

    if mobile.quantity < 0:
        errors.append("qunatity cannot be negative.")

    return errors