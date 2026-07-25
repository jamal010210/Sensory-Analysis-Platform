from PySide6.QtWidgets import (
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

from gui.result_views.base_result import BaseResultView

import json


class DescriptiveStatisticsView(BaseResultView):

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
                "Descriptive Statistics"
            )
        )


        summary = self.result["summary"]


        layout.addWidget(
            QLabel(
                f"Rows: {summary['rows']}"
            )
        )


        layout.addWidget(
            QLabel(
                f"Variables: {summary['columns']}"
            )
        )


        layout.addWidget(
            QLabel(
                "Statistics"
            )
        )


        layout.addWidget(
            self.create_statistics_table()
        )


        layout.addWidget(
            QLabel(
                "Missing Values"
            )
        )


        layout.addWidget(
            self.create_missing_table()
        )


        layout.addWidget(
            QLabel(
                "Data Types"
            )
        )


        layout.addWidget(
            self.create_types_table()
        )


        self.setLayout(
            layout
        )


    # -----------------------------
    # Statistics table
    # -----------------------------

    def create_statistics_table(self):

        statistics = (
            self.result["tables"]
            ["statistics"]
        )


        variables = list(
            statistics.keys()
        )


        metrics = list(
            statistics[variables[0]].keys()
        )


        table = QTableWidget()


        table.setRowCount(
            len(variables)
        )


        table.setColumnCount(
            len(metrics) + 1
        )


        table.setHorizontalHeaderLabels(
            [
                "Variable"
            ]
            +
            metrics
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


            for col, metric in enumerate(
                    metrics,
                    start=1
            ):

                value = (
                    statistics[variable]
                    [metric]
                )


                if isinstance(value, float):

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


    # -----------------------------
    # Missing values
    # -----------------------------

    def create_missing_table(self):

        missing = (
            self.result["tables"]
            ["missing"]
        )


        table = QTableWidget()


        table.setRowCount(
            len(missing)
        )


        table.setColumnCount(
            2
        )


        table.setHorizontalHeaderLabels(
            [
                "Variable",
                "Missing"
            ]
        )


        for row, variable in enumerate(
                missing
        ):

            table.setItem(
                row,
                0,
                QTableWidgetItem(
                    variable
                )
            )


            table.setItem(
                row,
                1,
                QTableWidgetItem(
                    str(
                        missing[variable]
                    )
                )
            )


        table.resizeColumnsToContents()


        return table


    # -----------------------------
    # Data types
    # -----------------------------

    def create_types_table(self):

        types = (
            self.result["tables"]
            ["data_types"]
        )


        table = QTableWidget()


        table.setRowCount(
            len(types)
        )


        table.setColumnCount(
            2
        )


        table.setHorizontalHeaderLabels(
            [
                "Variable",
                "Type"
            ]
        )


        for row, variable in enumerate(
                types
        ):

            table.setItem(
                row,
                0,
                QTableWidgetItem(
                    variable
                )
            )


            table.setItem(
                row,
                1,
                QTableWidgetItem(
                    types[variable]
                )
            )


        table.resizeColumnsToContents()


        return table