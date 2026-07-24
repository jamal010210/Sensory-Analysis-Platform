from database import Database
from importeur import CSVImporter, ExcelImporter
from datetime import datetime
import os
import pandas as pd


class DataManager:

    def __init__(self):

        self.db = Database()


    # -----------------------------
    # Records
    # -----------------------------

    def add_record(
            self,
            table,
            data
    ):

        self.db.add_record(
            table,
            data
        )


    def get_records(
            self,
            table,
            fields
    ):

        return self.db.get_records(
            table,
            fields
        )


    def delete_record(
            self,
            table,
            record_id
    ):

        self.db.delete_record(
            table,
            record_id
        )


    # -----------------------------
    # Datasets
    # -----------------------------

    def get_datasets(self):

        return self.db.get_datasets()


    def get_dataset(
            self,
            dataset_id
    ):

        return self.db.get_dataset(
            dataset_id
        )


    def get_dataset_table(
            self,
            dataset_id
    ):

        dataset = self.get_dataset(
            dataset_id
        )

        return dataset[2]


    def delete_dataset(
            self,
            dataset_id
    ):

        self.db.delete_dataset(
            dataset_id
        )


    def get_dataframe(
            self,
            dataset_id
    ):

        table = self.get_dataset_table(
            dataset_id
        )

        fields = self.get_columns(
            table
        )

        rows = self.get_records(
            table,
            fields
        )


        dataframe = pd.DataFrame(
            rows,
            columns=["id"] + fields
        )


        dataframe = self.clean_dataframe(
            dataframe
        )


        return dataframe

    def clean_dataframe(
            self,
            dataframe
    ):

        for column in dataframe.columns:

            dataframe[column] = dataframe[column].replace(
                "",
                None
            )

            dataframe[column] = dataframe[column].apply(
                lambda x:
                x.strip()
                if isinstance(x, str)
                else x
            )

            converted = pd.to_numeric(
                dataframe[column],
                errors="coerce"
            )

            if converted.notna().sum() == dataframe[column].notna().sum():
                dataframe[column] = converted

        return dataframe

    # -----------------------------
    # Import
    # -----------------------------

    def import_file(
            self,
            filepath
    ):

        if filepath.lower().endswith(".csv"):

            importer = CSVImporter()

        elif filepath.lower().endswith(".xlsx"):

            importer = ExcelImporter()

        else:

            raise ValueError(
                "Unsupported file type"
            )


        dataframe = importer.read(
            filepath
        )


        filename = os.path.basename(
            filepath
        )


        table_name = (
            os.path.splitext(filename)[0]
            .replace(" ", "_")
        )


        self.db.create_table(
            table_name,
            dataframe.columns
        )


        self.db.insert_dataframe(
            table_name,
            dataframe
        )


        self.db.add_dataset(
            table_name,
            table_name,
            filename,
            datetime.now().isoformat()
        )


        return table_name



    # -----------------------------
    # Analysis
    # -----------------------------

    def add_analysis(
            self,
            dataset_id,
            name,
            method,
            parameters,
            result,
            created
    ):

        self.db.add_analysis(
            dataset_id,
            name,
            method,
            parameters,
            result,
            created
        )


    def get_analyses(
            self,
            dataset_id
    ):

        return self.db.get_analyses(
            dataset_id
        )


    def get_analysis(
            self,
            analysis_id
    ):

        return self.db.get_analysis(
            analysis_id
        )


    def analysis_exists(
            self,
            dataset_id,
            analysis_type
    ):

        analyses = self.get_analyses(
            dataset_id
        )

        for analysis in analyses:

            if analysis[2] == analysis_type:

                return True


        return False



    # -----------------------------
    # Database info
    # -----------------------------

    def get_columns(
            self,
            table
    ):

        return self.db.get_columns(
            table
        )


    def close(self):

        self.db.close()