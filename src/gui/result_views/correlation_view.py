from PySide6.QtWidgets import (
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

from gui.result_views.base_result import BaseResultView

import json


class CorrelationView(BaseResultView):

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


        layout.addWidget(
            QLabel(
                "Correlation Analysis"
            )
        )


        summary = self.result["summary"]


        layout.addWidget(
            QLabel(
                f"Method: {summary['method']}"
            )
        )


        layout.addWidget(
            QLabel(
                f"Variables: {summary['variables']}"
            )
        )


        layout.addWidget(
            QLabel(
                "Correlation Matrix"
            )
        )


        layout.addWidget(
            self.create_correlation_table()
        )


        self.setLayout(
            layout
        )


    def create_correlation_table(self):

        correlation = (
            self.result["tables"]
            ["correlation"]
        )


        variables = list(
            correlation.keys()
        )


        table = QTableWidget()


        table.setRowCount(
            len(variables)
        )


        table.setColumnCount(
            len(variables) + 1
        )


        table.setHorizontalHeaderLabels(
            [
                "Variable"
            ]
            +
            variables
        )


        for row, variable in enumerate(
                variables
        ):

            table.setItem(
                row,
                0,
                QTableWidgetItem(
                    variable
                )
            )


            values = correlation[variable]


            for col, target in enumerate(
                    variables,
                    start=1
            ):

                value = values.get(
                    target,
                    None
                )


                if value is not None:

                    value = round(
                        value,
                        4
                    )


                table.setItem(
                    row,
                    col,
                    QTableWidgetItem(
                        str(value)
                    )
                )


        table.resizeColumnsToContents()


        return table