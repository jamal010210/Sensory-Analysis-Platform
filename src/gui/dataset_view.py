from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTabWidget
)
from gui.data_view import DataView
from gui.analysis_view import AnalysisView

class DatasetView(QWidget):

    def __init__(
            self,
            data_manager,
            dataset_id
    ):

        super().__init__()

        self.data = data_manager

        self.dataset_id = dataset_id


        self.create_ui()



    def create_ui(self):

        dataset = self.data.get_dataset(
            self.dataset_id
        )


        title = QLabel(
            dataset[1]
        )


        self.tabs = QTabWidget()

        data_tab = DataView(
            self.data,
            self.dataset_id
        )

        analysis_tab = AnalysisView(
            self.data,
            self.dataset_id
        )


        self.tabs.addTab(
            data_tab,
            "Data"
        )

        self.tabs.addTab(
            analysis_tab,
            "Analysis"
        )


        layout = QVBoxLayout()


        layout.addWidget(
            title
        )

        layout.addWidget(
            self.tabs
        )


        self.setLayout(
            layout
        )