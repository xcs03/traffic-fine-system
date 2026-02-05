import json
import os

class TextFileRepository:
    def __init__(self, fines_path="data/fines.json", violations_path="data/violations.json"):
        self.fines_path = fines_path
        self.violations_path = violations_path
        self._init_files()

    def _init_files(self):
        # 初始化数据文件（若不存在）
        if not os.path.exists("data"):
            os.makedirs("data")
        for path in [self.fines_path, self.violations_path]:
            if not os.path.exists(path):
                with open(path, "w") as f:
                    json.dump([], f)

    def get_all_violations(self):
        with open(self.violations_path, "r") as f:
            return json.load(f)

    def get_all_fines(self):
        with open(self.fines_path, "r") as f:
            return json.load(f)

    def save_fine(self, fine):
        fines = self.get_all_fines()
        fine["id"] = len(fines) + 1  # 自动生成唯一ID
        fines.append(fine)
        with open(self.fines_path, "w") as f:
            json.dump(fines, f, indent=2)
        return fine

    def get_fine_by_id(self, fine_id):
        fines = self.get_all_fines()
        return next((f for f in fines if f["id"] == fine_id), None)