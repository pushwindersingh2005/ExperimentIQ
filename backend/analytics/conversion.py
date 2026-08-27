def conversion_rate(conversions, users):
    if users <= 0:
        raise ValueError("Users must be greater than 0")

    return conversions / users