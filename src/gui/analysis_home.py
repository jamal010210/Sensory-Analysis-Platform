from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QMessageBox
)

from analysis.registry import ANALYSIS
from PySide6.QtCore import Qt
import json
from datetime import datetime

class AnalysisHome(QWidget):

    def __init__(
            self,
            data_manager,
            dataset_id,
            open_result_callback
    ):

        super().__init__()

        self.data = data_manager
        self.dataset_id = dataset_id
        self.open_result_callback = open_result_callback

        self.create_ui()

    def load_analyses(self):

        self.analysis_list.clear()

        analyses = self.data.get_analyses(
            self.dataset_id
        )

        for analysis in analyses:
            item = QListWidgetItem(
                analysis[1]
            )

            item.setData(
                Qt.UserRole,
                analysis[0]
            )

            self.analysis_list.addItem(
                item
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

        analysis_info = ANALYSIS[
            analysis_name
        ]

        analysis_class = analysis_info["analysis"]

        analysis = analysis_class()

        dataframe = self.data.get_dataframe(
            self.dataset_id
        )

        # Configuration step

        config_class = analysis_info["config"]

        if config_class:

            from PySide6.QtWidgets import QDialog

            dialog = config_class(
                dataframe.columns.tolist()
            )

            if dialog.exec() != QDialog.Accepted:
                return

            parameters = dialog.get_parameters()


        else:

            parameters = {}

        result = analysis.run(
            dataframe,
            parameters
        )

        self.data.add_analysis(
            self.dataset_id,
            analysis.name,
            analysis_name,
            json.dumps(parameters),
            json.dumps(result),
            datetime.now().isoformat()
        )

        self.load_analyses()

    def open_result(self, item):

        analysis_id = item.data(
            Qt.UserRole
        )

        self.open_result_callback(
            analysis_id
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