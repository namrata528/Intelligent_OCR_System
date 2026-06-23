import re


def validate_data(data):

    validation_results = {}

    phone = data.get("phone", "")
    email = data.get("email", "")
    aadhaar = data.get("aadhaar", "")
    pan = data.get("pan", "")
    gst = data.get("gst", "")

    # Phone
    if phone:
        validation_results["phone"] = bool(
            re.match(r"^[6-9]\d{9}$", phone)
        )

    # Email
    if email:
        validation_results["email"] = bool(
            re.match(
                r"^[\w\.-]+@[\w\.-]+\.\w+$",
                email
            )
        )

    # Aadhaar
    if aadhaar:
        validation_results["aadhaar"] = bool(
            re.match(r"^\d{12}$", aadhaar)
        )

    # PAN
    if pan:
        validation_results["pan"] = bool(
            re.match(
                r"^[A-Z]{5}[0-9]{4}[A-Z]$",
                pan
            )
        )

    # GST
    if gst:
        validation_results["gst"] = bool(
            re.match(
                r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][A-Z0-9]{3}$",
                gst
            )
        )

    return validation_results