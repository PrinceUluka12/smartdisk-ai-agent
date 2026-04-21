from PyQt5.QtWidgets import (
    QMainWindow, QPushButton, QVBoxLayout,
    QWidget, QLabel, QTextEdit, QFileDialog
)

from scanner import DiskScanner
from analyzer import Analyzer
from ai_explainer import AIExplainer


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SmartDisk AI Agent")
        self.setGeometry(200, 200, 900, 600)

        self.layout = QVBoxLayout()

        self.label = QLabel("Select a folder to scan")
        self.layout.addWidget(self.label)

        self.btn_select = QPushButton("Select Folder")
        self.btn_select.clicked.connect(self.select_folder)
        self.layout.addWidget(self.btn_select)

        self.btn_scan = QPushButton("Scan Disk")
        self.btn_scan.clicked.connect(self.scan_disk)
        self.layout.addWidget(self.btn_scan)

        self.output = QTextEdit()
        self.layout.addWidget(self.output)

        container = QWidget()
        container.setLayout(self.layout)
        self.setCentralWidget(container)

        self.path = None
        self.results = []

    def select_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            self.path = folder
            self.label.setText(f"Selected: {folder}")

    def scan_disk(self):
        if not self.path:
            self.output.setText("Please select a folder first.")
            return

        scanner = DiskScanner(self.path)
        data = scanner.scan()

        analyzer = Analyzer(data)
        top = analyzer.top_n(10)

        output_text = "Top Disk Usage:\n\n"

        for path, size in top:
            output_text += f"{path} -> {analyzer.format_size(size)}\n"

        self.output.setText(output_text)

        # AI explanation
        ai = AIExplainer()
        explanation = ai.explain(top)

        self.output.append("\n\n🤖 AI Insights:\n")
        self.output.append(explanation)