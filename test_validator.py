from modules.validator import validate_data

sample_data = {
    "phone": "9876543210",
    "email": "test@gmail.com",
    "aadhaar": "123412341234",
    "pan": "ABCDE1234F",
    "gst": "27ABCDE1234F1Z5"
}

result = validate_data(sample_data)

print(result)