import numpy as np
import pandas as pd

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


class PCAAnalysis:

    name = "PCA"


    def run(
            self,
            dataframe,
            parameters
    ):

        columns = parameters["columns"]


        data = dataframe[
            columns
        ].copy()


        # Remove rows with missing values
        data = data.dropna()


        # Standardize
        scaler = StandardScaler()

        scaled_data = scaler.fit_transform(
            data
        )


        # PCA
        pca = PCA()

        scores = pca.fit_transform(
            scaled_data
        )


        explained_variance = (
            pca.explained_variance_ratio_
            .tolist()
        )


        cumulative_variance = (
            np.cumsum(
                pca.explained_variance_ratio_
            ).tolist()
        )


        # Loadings
        loadings = pd.DataFrame(

            pca.components_.T,

            index=columns,

            columns=[
                f"PC{i + 1}"
                for i in range(
                    pca.n_components_
                )
            ]

        )


        # Scores
        score_table = pd.DataFrame(

            scores,

            columns=[
                f"PC{i + 1}"
                for i in range(
                    pca.n_components_
                )
            ]

        )


        return {

            "summary": {

                "rows":
                    len(data),

                "variables":
                    len(columns),

                "components":
                    pca.n_components_

            },


            "tables": {

                "explained_variance":
                    explained_variance,

                "cumulative_variance":
                    cumulative_variance,

                "loadings":
                    loadings.to_dict(),

                "scores":
                    score_table.to_dict()

            },


            "plots": {

                "scree": {

                    "x": [
                        f"PC{i + 1}"
                        for i in range(
                            pca.n_components_
                        )
                    ],

                    "y":
                        explained_variance

                },


                "score_plot": {

                    "PC1":
                        score_table["PC1"].tolist(),

                    "PC2":
                        score_table["PC2"].tolist()

                    if pca.n_components_ > 1

                    else []

                }

            },


            "parameters":
                parameters

        }