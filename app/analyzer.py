class Analyzer:
    def __init__(self, results):
        self.results = results

    def top_n(self, n=10):
        sorted_data = sorted(self.results, key=lambda x: x[1], reverse=True)
        return sorted_data[:n]

    def format_size(self, size):
        for unit in ["B", "KB", "MB", "GB", "TB"]:
            if size < 1024:
                return f"{size:.2f}{unit}"
            size /= 1024