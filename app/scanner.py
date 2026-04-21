from pathlib import Path
import os

class DiskScanner:
    def __init__(self, root_path):
        self.root_path = Path(root_path)
        self.results = []

    def get_size(self, path: Path):
        total = 0
        try:
            for item in path.rglob("*"):
                if item.is_file():
                    try:
                        total += item.stat().st_size
                    except:
                        pass
        except:
            pass
        return total

    def scan(self):
        self.results.clear()

        for item in self.root_path.iterdir():
            try:
                if item.is_dir():
                    size = self.get_size(item)
                    self.results.append((str(item), size))
                elif item.is_file():
                    self.results.append((str(item), item.stat().st_size))
            except:
                continue

        return self.results