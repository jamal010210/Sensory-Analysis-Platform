import sqlite3
import settings


class Database:

    def __init__(self):

        self.connection = sqlite3.connect(
            settings.DATABASE_NAME
        )

        self.cursor = self.connection.cursor()

        self.create_dataset_table()

        self.create_analysis_table()

    # -----------------------------
    # Dataset management
    # -----------------------------

    def create_dataset_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS datasets (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,

            table_name TEXT UNIQUE,

            filename TEXT,

            import_date TEXT

        )
        """)

        self.connection.commit()


    def add_dataset(
        self,
        name,
        table_name,
        filename,
        import_date
    ):

        self.cursor.execute(
            """
            INSERT INTO datasets
            (
                name,
                table_name,
                filename,
                import_date
            )

            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                table_name,
                filename,
                import_date
            )
        )

        self.connection.commit()


    def get_datasets(self):

        self.cursor.execute(
            """
            SELECT
                id,
                name,
                table_name,
                filename,
                import_date

            FROM datasets
            """
        )

        return self.cursor.fetchall()

    def get_dataset(self, dataset_id):

        self.cursor.execute(
            """
            SELECT
                id,
                name,
                table_name,
                filename,
                import_date

            FROM datasets

            WHERE id=?
            """,
            (dataset_id,)
        )

        return self.cursor.fetchone()

    def delete_table(self, table_name):

        self.cursor.execute(
            f"""
            DROP TABLE IF EXISTS {table_name}
            """
        )

        self.connection.commit()

    def delete_dataset(self, dataset_id):

        dataset = self.get_dataset(
            dataset_id
        )

        if dataset is None:
            return

        table_name = dataset[2]

        self.cursor.execute(
            """
            DELETE FROM analyses
            WHERE dataset_id=?
            """,
            (dataset_id,)
        )

        self.delete_table(
            table_name
        )

        self.cursor.execute(
            """
            DELETE FROM datasets
            WHERE id=?
            """,
            (dataset_id,)
        )

        self.connection.commit()

    # -----------------------------
    # Analysis management
    # -----------------------------

    def create_analysis_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS analyses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            dataset_id INTEGER,

            name TEXT,

            method TEXT,

            parameters TEXT,

            result TEXT,

            created TEXT

        )
        """)

        self.connection.commit()

    def add_analysis(
            self,
            dataset_id,
            name,
            method,
            parameters,
            result,
            created
    ):

        self.cursor.execute(
            """
            INSERT INTO analyses
            (
                dataset_id,
                name,
                method,
                parameters,
                result,
                created
            )

            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                dataset_id,
                name,
                method,
                parameters,
                result,
                created
            )
        )

        self.connection.commit()

    def get_analysis(
            self,
            analysis_id
    ):

        self.cursor.execute(
            """
            SELECT

                id,
                name,
                method,
                parameters,
                result,
                created

            FROM analyses

            WHERE id=?

            """,
            (analysis_id,)
        )

        return self.cursor.fetchone()

    def get_analyses(
            self,
            dataset_id
    ):

        self.cursor.execute(
            """
            SELECT

                id,
                name,
                method,
                created

            FROM analyses

            WHERE dataset_id=?

            """,
            (dataset_id,)
        )

        return self.cursor.fetchall()

    # -----------------------------
    # Dynamic tables
    # -----------------------------

    def create_table(
        self,
        table_name,
        columns
    ):

        column_sql = ", ".join(
            f"{column} TEXT"
            for column in columns
        )

        self.cursor.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {table_name}
            (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                {column_sql}

            )
            """
        )

        self.connection.commit()


    def get_tables(self):

        self.cursor.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            AND name NOT LIKE 'sqlite_%'
            """
        )

        return [
            row[0]
            for row in self.cursor.fetchall()
        ]


    def get_columns(
        self,
        table_name
    ):

        self.cursor.execute(
            f"PRAGMA table_info({table_name})"
        )

        return [
            row[1]
            for row in self.cursor.fetchall()
            if row[1] != "id"
        ]

    def insert_dataframe(
            self,
            table_name,
            dataframe
    ):
        columns = list(
            dataframe.columns
        )

        column_names = ", ".join(
            columns
        )

        placeholders = ", ".join(
            "?" for _ in columns
        )

        for _, row in dataframe.iterrows():
            self.cursor.execute(
                f"""
                INSERT INTO {table_name}
                (
                    {column_names}
                )

                VALUES ({placeholders})
                """,
                tuple(row)
            )

        self.connection.commit()

    # -----------------------------
    # Records
    # -----------------------------

    def add_record(
        self,
        table,
        data
    ):

        columns = ", ".join(
            data.keys()
        )

        values = ", ".join(
            "?" for _ in data
        )

        self.cursor.execute(
            f"""
            INSERT INTO {table}
            ({columns})

            VALUES ({values})
            """,
            tuple(data.values())
        )

        self.connection.commit()


    def get_records(
        self,
        table,
        fields
    ):

        columns = ", ".join(fields)

        self.cursor.execute(
            f"""
            SELECT
                id,
                {columns}

            FROM {table}
            """
        )

        return self.cursor.fetchall()


    def delete_record(
        self,
        table,
        record_id
    ):

        self.cursor.execute(
            f"""
            DELETE FROM {table}
            WHERE id=?
            """,
            (record_id,)
        )

        self.connection.commit()


    def close(self):

        self.connection.close()
