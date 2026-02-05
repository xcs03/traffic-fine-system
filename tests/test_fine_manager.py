import pytest
import sys
sys.path.append("C:\\Users\\14709\\PyCharmProjects\\traffic-fine-system")  # 把你项目的根目录路径填进来
from src.business_logic.fine_manager import FineManager

@pytest.fixture
def fine_manager():
    return FineManager()

def test_create_fine_valid_data(fine_manager):
    # 先初始化测试数据（假设violations.json中有"speeding"类型）
    fine = fine_manager.create_fine("ABC-123", "speeding", "2024-05-20", 150.0)
    assert fine["license_plate"] == "ABC-123"
    assert fine["status"] == "unpaid"

def test_create_fine_invalid_date(fine_manager):
    with pytest.raises(ValueError):
        fine_manager.create_fine("ABC-123", "speeding", "20-05-2024", 150.0)

def test_get_fine_by_id_not_found(fine_manager):
    with pytest.raises(ValueError):
        fine_manager.get_fine_details(999)