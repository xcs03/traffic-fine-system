
from src.data_access.text_file_repository import TextFileRepository
from src.business_logic.validator import Validator




class FineManager:
    def __init__(self):
        self.repository = TextFileRepository()
        self.valid_violation_types = self._load_valid_violations()

    def _load_valid_violations(self):
        violations = self.repository.get_all_violations()
        return [v["type"] for v in violations]

    def create_fine(self, license_plate, violation_type, violation_date, amount):
        # 数据验证
        Validator.validate_license_plate(license_plate)
        Validator.validate_violation_type(violation_type, self.valid_violation_types)
        Validator.validate_date(violation_date)

        # 构建罚款记录
        fine = {
            "license_plate": license_plate,
            "violation_type": violation_type,
            "violation_date": violation_date,
            "amount": float(amount),
            "status": "unpaid"
        }

        return self.repository.save_fine(fine)

    def get_fine_details(self, fine_id):
        fine = self.repository.get_fine_by_id(fine_id)
        if not fine:
            raise ValueError(f"Fine with ID {fine_id} not found")
        return fine

    def get_fines_by_plate(self, license_plate):
        fines = self.repository.get_all_fines()
        return [f for f in fines if f["license_plate"].lower() == license_plate.lower()]