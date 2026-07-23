from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QListWidget,
    QPushButton
)

from analysis.registry import ANALYSIS
from PySide6.QtWidgets import QMessageBox
import json
from datetime import datetime

class AnalysisHome(QWidget):

    def __init__(
            self,
            data_manager,
            dataset_id,
            parent_tabs
    ):

        super().__init__()

        self.data = data_manager
        self.dataset_id = dataset_id
        self.parent_tabs = parent_tabs

        self.create_ui()

    def load_analyses(self):

        self.analysis_list.clear()

        analyses = self.data.get_analyses(
            self.dataset_id
        )

        for analysis in analyses:
            self.analysis_list.addItem(
                analysis[1]
            )

    def run_analysis(self):

        item = self.available_list.currentItem()

        if item is None:
            QMessageBox.information(
                self,
                "No Analysis",
                "Please select an analysis first."
            )

            return

        analysis_name = item.text()

        analysis_class = ANALYSIS[
            analysis_name
        ]

        analysis = analysis_class()

        dataframe = self.data.get_dataframe(
            self.dataset_id
        )

        result = analysis.run(
            dataframe
        )

        self.data.add_analysis(
            self.dataset_id,
            analysis.name,
            analysis_name,
            json.dumps({}),
            json.dumps(result),
            datetime.now().isoformat()
        )

        self.load_analyses()

    def open_result(self, item):

        name = item.text()

        analyses = self.data.get_analyses(
            self.dataset_id
        )

        for analysis in analyses:

            if analysis[1] == name:
                result = self.data.get_analysis(
                    analysis[0]
                )

                self.show_result(
                    result
                )

                break

    def show_result(self, analysis):

        tab = QWidget()

        layout = QVBoxLayout()

        label = QLabel(
            str(analysis[4])
        )

        layout.addWidget(
            label
        )

        tab.setLayout(
            layout
        )

        self.parent_tabs.addTab(
            tab,
            analysis[1]
        )

        self.parent_tabs.setCurrentWidget(
            tab
        )

    def create_ui(self):

        layout = QVBoxLayout()

        # Available analyses
        layout.addWidget(
            QLabel("Available Analyses")
        )

        self.available_list = QListWidget()

        for name in ANALYSIS.keys():

            self.available_list.addItem(name)

        layout.addWidget(
            self.available_list
        )

        self.run_button = QPushButton(
            "Run"
        )

        layout.addWidget(
            self.run_button
        )

        # Existing analyses
        layout.addWidget(
            QLabel("Existing Analyses")
        )

        self.analysis_list = QListWidget()

        layout.addWidget(
            self.analysis_list
        )

        self.setLayout(
            layout
        )

        self.load_analyses()

        self.run_button.clicked.connect(
            self.run_analysis
        )

        self.analysis_list.itemClicked.connect(
            self.open_result
        )