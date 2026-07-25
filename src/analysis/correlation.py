import pandas as pd


class CorrelationAnalysis:

    name = "Correlation"


    def run(
            self,
            dataframe,
            parameters
    ):

        columns = parameters["columns"]

        method = parameters["method"].lower()


        data = dataframe[
            columns
        ]


        correlation = data.corr(
            method=method
        )


        return {

            "summary": {

                "variables":
                    len(columns),

                "method":
                    parameters["method"]

            },


            "tables": {

                "correlation":
                    correlation.to_dict()

            },


            "plots": {

            },


            "parameters":
                parameters

        }