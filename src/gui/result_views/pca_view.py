from PySide6.QtWidgets import (
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QWidget
)

from gui.result_views.base_result import BaseResultView

import json

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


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


    # -----------------------------
    # Main UI
    # -----------------------------

    def create_ui(self):

        layout = QVBoxLayout()


        layout.addWidget(
            self.create_summary()
        )


        layout.addWidget(
            QLabel(
                "Explained Variance"
            )
        )


        layout.addWidget(
            self.create_variance_table()
        )


        layout.addWidget(
            QLabel(
                "Loading Matrix"
            )
        )


        layout.addWidget(
            self.create_loading_table()
        )


        layout.addWidget(
            QLabel(
                "PCA Score Plot"
            )
        )


        layout.addWidget(
            self.create_score_plot()
        )


        self.setLayout(
            layout
        )


    # -----------------------------
    # Summary
    # -----------------------------

    def create_summary(self):

        widget = QWidget()

        layout = QVBoxLayout()


        summary = self.result["summary"]

        parameters = self.result["parameters"]


        layout.addWidget(
            QLabel(
                "Principal Component Analysis"
            )
        )


        layout.addWidget(
            QLabel(
                "Variables: "
                + ", ".join(
                    parameters["columns"]
                )
            )
        )


        layout.addWidget(
            QLabel(
                f"Samples: {summary['rows']}"
            )
        )


        layout.addWidget(
            QLabel(
                f"Variables: {summary['variables']}"
            )
        )


        layout.addWidget(
            QLabel(
                f"Components: {summary['components']}"
            )
        )


        widget.setLayout(
            layout
        )

        return widget


    # -----------------------------
    # Explained variance
    # -----------------------------

    def create_variance_table(self):

        variance = (
            self.result["tables"]
            ["explained_variance"]
        )

        cumulative = (
            self.result["tables"]
            ["cumulative_variance"]
        )


        table = QTableWidget()


        table.setRowCount(
            len(variance)
        )

        table.setColumnCount(
            3
        )


        table.setHorizontalHeaderLabels(
            [
                "Component",
                "Variance",
                "Cumulative"
            ]
        )


        for i in range(
            len(variance)
        ):

            table.setItem(
                i,
                0,
                QTableWidgetItem(
                    f"PC{i+1}"
                )
            )


            table.setItem(
                i,
                1,
                QTableWidgetItem(
                    f"{variance[i]:.4f}"
                )
            )


            table.setItem(
                i,
                2,
                QTableWidgetItem(
                    f"{cumulative[i]:.4f}"
                )
            )


        table.resizeColumnsToContents()


        return table


    # -----------------------------
    # Loading matrix
    # -----------------------------

    def create_loading_table(self):

        loadings = (
            self.result["tables"]
            ["loadings"]
        )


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
            [
                "Variable"
            ]
            +
            components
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


            for col, component in enumerate(
                    components,
                    start=1
            ):

                value = (
                    loadings[variable]
                    [component]
                )


                table.setItem(
                    row,
                    col,
                    QTableWidgetItem(
                        f"{value:.4f}"
                    )
                )


        table.resizeColumnsToContents()


        return table


    # -----------------------------
    # Score plot
    # -----------------------------

    def create_score_plot(self):

        scores = (
            self.result["plots"]
            ["score_plot"]
        )


        figure = Figure(
            figsize=(5, 4)
        )


        canvas = FigureCanvasQTAgg(
            figure
        )


        ax = figure.add_subplot(
            111
        )


        x = scores["PC1"]

        y = scores["PC2"]


        ax.scatter(
            x,
            y
        )


        ax.set_xlabel(
            "PC1"
        )

        ax.set_ylabel(
            "PC2"
        )


        ax.set_title(
            "PCA Score Plot"
        )


        return canvas