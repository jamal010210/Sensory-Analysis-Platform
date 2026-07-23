from PySide6.QtWidgets import (
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)
from PySide6.QtGui import QPixmap

from gui.result_views.base_result import BaseResultView

import json


class PCAView(BaseResultView):

    def __init__(
            self,
            data_manager,
            analysis
    ):

        super().__init__(
            data_manager,
            analysis
        )

        self.result = json.loads(
            analysis[4]
        )

        self.create_ui()


    def create_ui(self):

        layout = QVBoxLayout()


        # Explained variance

        layout.addWidget(
            QLabel(
                "Explained Variance"
            )
        )


        variance = self.result["summary"][
            "explained_variance"
        ]


        variance_table = QTableWidget()

        variance_table.setRowCount(
            1
        )

        variance_table.setColumnCount(
            len(variance)
        )


        variance_table.setHorizontalHeaderLabels(
            [
                f"PC{i+1}"
                for i in range(len(variance))
            ]
        )


        for col, value in enumerate(variance):

            variance_table.setItem(
                0,
                col,
                QTableWidgetItem(
                    str(round(value, 3))
                )
            )


        layout.addWidget(
            variance_table
        )


        # Loadings

        layout.addWidget(
            QLabel(
                "Loadings"
            )
        )


        loadings = self.result["tables"]["loadings"]


        variables = list(
            loadings.keys()
        )

        components = list(
            loadings[variables[0]].keys()
        )


        table = QTableWidget()


        table.setRowCount(
            len(variables)
        )

        table.setColumnCount(
            len(components) + 1
        )


        table.setHorizontalHeaderLabels(
            ["Variable"] + components
        )


        for row, variable in enumerate(variables):

            table.setItem(
                row,
                0,
                QTableWidgetItem(variable)
            )


            for col, component in enumerate(
                    components,
                    start=1
            ):

                value = loadings[variable][component]


                table.setItem(
                    row,
                    col,
                    QTableWidgetItem(
                        str(round(value, 3))
                    )
                )


        layout.addWidget(
            table
        )

        plot_path = self.result["plots"].get(
            "scores_plot"
        )

        if plot_path:
            layout.addWidget(
                QLabel("Scores Plot")
            )

            image = QLabel()

            image.setPixmap(
                QPixmap(plot_path)
            )

            layout.addWidget(
                image
            )

        self.setLayout(
            layout
        )