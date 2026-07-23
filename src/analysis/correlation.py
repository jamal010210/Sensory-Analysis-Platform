import pandas as pd


class CorrelationAnalysis:

    name = "Correlation"


    def run(
            self,
            dataframe
    ):

        dataframe = dataframe.drop(
            columns=["id"],
            errors="ignore"
        )


        numeric_data = dataframe.apply(
            pd.to_numeric,
            errors="coerce"
        )


        numeric_data = numeric_data.dropna(
            axis=1,
            how="all"
        )


        correlation = numeric_data.corr()


        return {

            "summary": {
                "variables": list(
                    correlation.columns
                )
            },

            "tables": {
                "correlation": correlation.to_dict()
            },

            "plots": {},

            "parameters": {
                "method": "pearson"
            }
        }