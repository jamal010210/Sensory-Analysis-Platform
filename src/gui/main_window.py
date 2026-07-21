from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QDockWidget
)
from data_manager import DataManager
from gui.dataset_panel import DatasetPanel
from PySide6.QtCore import Qt
from gui.dataset_view import DatasetView

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Sensory Science Platform"
        )

        self.resize(
            1200,
            800
        )

        self.data = DataManager()

        self.create_central_workspace()

        self.create_dataset_dock()

        self.create_menus()


    # ---------------------------------
    # Central workspace
    # ---------------------------------

    def create_central_workspace(self):

        self.workspace = QWidget()


        layout = QVBoxLayout()


        self.workspace.setLayout(
            layout
        )


        self.setCentralWidget(
            self.workspace
        )



    # ---------------------------------
    # Menus
    # ---------------------------------

    def create_menus(self):
        view_menu = self.menuBar().addMenu(
            "View"
        )

        view_menu.addAction(
            self.dataset_dock.toggleViewAction()
        )

    def create_dataset_dock(self):
        self.dataset_dock = QDockWidget(
            "Datasets"
        )

        self.dataset_panel = DatasetPanel(
            self.data
        )

        self.dataset_panel.dataset_selected.connect(
            self.open_dataset
        )

        self.dataset_dock.setWidget(
            self.dataset_panel
        )

        self.addDockWidget(
            Qt.LeftDockWidgetArea,
            self.dataset_dock
        )

    def open_dataset(self, dataset_id):
        view = DatasetView(
            self.data,
            dataset_id
        )

        self.setCentralWidget(
            view
        )