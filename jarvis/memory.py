import json
import os

class Memory:
    def __init__(self, file_path="data/memory.json"):
        self.file_path = file_path
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

        # Initialize file safely
        if not os.path.exists(self.file_path) or os.stat(self.file_path).st_size == 0:
            self._write_empty()

    def _write_empty(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)

    def get_raw(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            # Auto-fix corrupted JSON
            self._write_empty()
            return []

    def add(self, role, message):
        history = self.get_raw()
        history.append({"role": role, "message": message})

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=4, ensure_ascii=False)

    def get_history(self):
        history = self.get_raw()
        return "\n".join(
            f"{h['role'].capitalize()}: {h['message']}" for h in history
        )

    def clear(self):
        self._write_empty()
