from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTabWidget
)

from gui.analysis_home import AnalysisHome


class AnalysisView(QWidget):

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

        self.tabs = QTabWidget()

        self.home = AnalysisHome(
            self.data,
            self.dataset_id,
            self.tabs
        )

        self.tabs.addTab(
            self.home,
            "Home"
        )


        layout = QVBoxLayout()

        layout.addWidget(
            self.tabs
        )

        self.setLayout(
            layout
        )