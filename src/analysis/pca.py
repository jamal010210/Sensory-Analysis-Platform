import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

import matplotlib.pyplot as plt
import os

class PCAAnalysis:

    name = "PCA"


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


        scaler = StandardScaler()

        scaled_data = scaler.fit_transform(
            numeric_data
        )


        pca = PCA()

        scores = pca.fit_transform(
            scaled_data
        )


        scores_df = pd.DataFrame(
            scores,
            columns=[
                f"PC{i+1}"
                for i in range(scores.shape[1])
            ]
        )

        plot_path = "pca_scores.png"

        plt.figure(
            figsize=(6, 5)
        )

        plt.scatter(
            scores_df["PC1"],
            scores_df["PC2"]
        )

        plt.xlabel("PC1")
        plt.ylabel("PC2")
        plt.title("PCA Scores Plot")

        plt.savefig(
            plot_path,
            bbox_inches="tight"
        )

        plt.close()

        loadings_df = pd.DataFrame(
            pca.components_.T,
            index=numeric_data.columns,
            columns=[
                f"PC{i+1}"
                for i in range(scores.shape[1])
            ]
        )


        return {

            "summary": {
                "variables": list(
                    numeric_data.columns
                ),

                "explained_variance":
                    pca.explained_variance_ratio_.tolist()
            },


            "tables": {

                "scores":
                    scores_df.to_dict(),

                "loadings":
                    loadings_df.to_dict()

            },

            "plots": {
                "scores_plot": plot_path
            },


            "parameters": {
                "method": "PCA",
                "scaling": "standard"
            }
        }