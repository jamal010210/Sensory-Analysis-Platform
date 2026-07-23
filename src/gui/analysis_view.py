from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTabWidget
)

from gui.analysis_home import AnalysisHome
from gui.result_views.registry import RESULT_VIEWS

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

    def close_tab(self, index):
        # Never allow Home to close
        if index == 0:
            return

        self.tabs.removeTab(index)

    def open_result(self, analysis_id):

        analysis = self.data.get_analysis(
            analysis_id
        )

        if analysis is None:
            return


        result_class = RESULT_VIEWS.get(
            analysis[2]  # method
        )

        if result_class is None:
            return

        result_view = result_class(
            self.data,
            analysis
        )

        self.tabs.addTab(
            result_view,
            analysis[1]
        )

        self.tabs.setCurrentWidget(
            result_view
        )

    def create_ui(self):

        self.tabs = QTabWidget()

        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)

        self.home = AnalysisHome(
            self.data,
            self.dataset_id,
            self.open_result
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