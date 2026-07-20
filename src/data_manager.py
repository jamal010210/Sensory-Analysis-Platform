from database import Database
from importeur import CSVImporter, ExcelImporter
from datetime import datetime
import os


class DataManager:

    def __init__(self):

        self.db = Database()


    # -----------------------------
    # Records
    # -----------------------------

    def add_record(self, table, data):

        self.db.add_record(
            table,
            data
        )


    def get_records(self, table, fields):

        return self.db.get_records(
            table,
            fields
        )


    def delete_record(self, table, record_id):

        self.db.delete_record(
            table,
            record_id
        )

    # -----------------------------
    # Datasets
    # -----------------------------

    def get_datasets(self):

        return self.db.get_datasets()

    def get_dataset(self, dataset_id):

        return self.db.get_dataset(
            dataset_id
        )

    def delete_dataset(self, dataset_id):

        self.db.delete_dataset(
            dataset_id
        )

    # -----------------------------
    # Import
    # -----------------------------

    def import_file(self, filepath):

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


        table_name = os.path.splitext(
            filename
        )[0]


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
    # Database info
    # -----------------------------

    def get_columns(self, table):

        return self.db.get_columns(
            table
        )


    def close(self):

        self.db.close()