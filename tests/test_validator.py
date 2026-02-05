import pytest
from src.business_logic.validator import Validator

# 测试验证器类的所有核心方法
def test_validate_license_plate_valid():
    """测试合法的车牌格式"""
    # 合法案例：含横线、纯字母数字、长度在5-10之间
    valid_plates = ["ABC-123", "XYZ789", "12345", "A1B2C3-D4"]
    for plate in valid_plates:
        assert Validator.validate_license_plate(plate) is True

def test_validate_license_plate_invalid():
    """测试非法的车牌格式"""
    # 非法案例：长度过短、过长、含特殊字符、空值
    invalid_plates = ["AB12", "ABCDEFGHIJK", "ABC!123", "", "123 456"]
    for plate in invalid_plates:
        with pytest.raises(ValueError, match="Invalid license plate format"):
            Validator.validate_license_plate(plate)

def test_validate_violation_type_valid():
    """测试合法的违规类型"""
    valid_types = ["speeding", "red_light", "parking"]
    assert Validator.validate_violation_type("speeding", valid_types) is True
    assert Validator.validate_violation_type("red_light", valid_types) is True

def test_validate_violation_type_invalid():
    """测试非法的违规类型"""
    valid_types = ["speeding", "red_light", "parking"]
    with pytest.raises(ValueError, match="Invalid violation type. Valid types: speeding, red_light, parking"):
        Validator.validate_violation_type("drunk_driving", valid_types)

def test_validate_date_valid():
    """测试合法的日期格式（YYYY-MM-DD）"""
    valid_dates = ["2024-01-01", "2024-12-31", "2023-02-28"]
    for date_str in valid_dates:
        assert Validator.validate_date(date_str) is True

def test_validate_date_invalid():
    """测试非法的日期格式"""
    invalid_dates = ["2024/01/01", "01-01-2024", "2024-13-01", "2024-02-30", "abc"]
    for date_str in invalid_dates:
        with pytest.raises(ValueError, match="Invalid date format. Use YYYY-MM-DD"):
            Validator.validate_date(date_str)