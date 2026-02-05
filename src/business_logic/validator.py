from datetime import datetime

class Validator:
    @staticmethod
    def validate_violation_type(violation_type, valid_types):
        if violation_type not in valid_types:
            raise ValueError(f"Invalid violation type. Valid types: {', '.join(valid_types)}")
        return True

    @staticmethod
    def validate_date(date_str):
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            raise ValueError("Invalid date format. Use YYYY-MM-DD")

    @staticmethod
    def validate_license_plate(plate):
        if not (len(plate) >= 5 and len(plate) <= 10 and plate.replace("-", "").isalnum()):
            raise ValueError("Invalid license plate format")
        return True