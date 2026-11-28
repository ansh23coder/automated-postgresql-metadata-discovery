
class MetadataRepository:
    """Stores discovered database metadata in PostgreSQL."""

    def __init__(self, connection):
        self.connection = connection

    def _execute(self, query, params=None, fetch_one=False):
        with self.connection.cursor() as cursor:
            cursor.execute(query, params or ())

            if fetch_one:
                return cursor.fetchone()

    def create_discovery_run(self, source_name):
        query = """
            INSERT INTO metadata.discovery_runs (source_name, status)
            VALUES (%s, 'RUNNING')
            RETURNING run_id;
        """
        result = self._execute(query, (source_name,), fetch_one=True)
        return result[0]

    def save_metadata(self, run_id, metadata):
        try:
            for schema_name, schema_data in metadata.items():
                schema_result = self._execute(
                    """
                    INSERT INTO metadata.schemas (run_id, schema_name)
                    VALUES (%s, %s)
                    RETURNING schema_id;
                    """,
                    (run_id, schema_name),
                    fetch_one=True
                )
                schema_id = schema_result[0]

                for table_name, table_data in schema_data.items():
                    table_result = self._execute(
                        """
                        INSERT INTO metadata.tables
                            (schema_id, table_name, table_type)
                        VALUES (%s, %s, %s)
                        RETURNING table_id;
                        """,
                        (
                            schema_id,
                            table_name,
                            table_data.get("table_type", "BASE TABLE")
                        ),
                        fetch_one=True
                    )
                    table_id = table_result[0]

                    self._save_columns(table_id, table_data.get("columns", []))
                    self._save_constraints(
                        table_id, table_data.get("constraints", [])
                    )
                    self._save_indexes(
                        table_id, table_data.get("indexes", [])
                    )
                    self._save_relationships(
                        table_id, table_data.get("relationships", [])
                    )

            self._execute(
                """
                UPDATE metadata.discovery_runs
                SET status = 'COMPLETED',
                    completed_at = CURRENT_TIMESTAMP
                WHERE run_id = %s;
                """,
                (run_id,)
            )
            self.connection.commit()

        except Exception as error:
            self.connection.rollback()
            self._execute(
                """
                UPDATE metadata.discovery_runs
                SET status = 'FAILED',
                    completed_at = CURRENT_TIMESTAMP,
                    error_message = %s
                WHERE run_id = %s;
                """,
                (str(error), run_id)
            )
            self.connection.commit()
            raise

    def _save_columns(self, table_id, columns):
        query = """
            INSERT INTO metadata.columns (
                table_id, column_name, ordinal_position,
                data_type, udt_name, is_nullable, max_length,
                numeric_precision, numeric_scale, column_default,
                is_identity, is_generated
            )
            VALUES (
                %s, %s, %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s
            );
        """

        with self.connection.cursor() as cursor:
            for column in columns:
                cursor.execute(query, (
                    table_id,
                    column.get("column_name"),
                    column.get("ordinal_position"),
                    column.get("data_type"),
                    column.get("udt_name"),
                    column.get("is_nullable") in (True, "YES"),
                    column.get("character_maximum_length"),
                    column.get("numeric_precision"),
                    column.get("numeric_scale"),
                    column.get("column_default"),
                    column.get("is_identity"),
                    column.get("is_generated")
                ))

    def _save_constraints(self, table_id, constraints):
        query = """
            INSERT INTO metadata.constraints
                (table_id, constraint_name, constraint_type, column_name)
            VALUES (%s, %s, %s, %s);
        """

        with self.connection.cursor() as cursor:
            for item in constraints:
                cursor.execute(query, (
                    table_id,
                    item.get("constraint_name"),
                    item.get("constraint_type"),
                    item.get("column_name")
                ))

    def _save_indexes(self, table_id, indexes):
        query = """
            INSERT INTO metadata.indexes
                (table_id, index_name, index_definition)
            VALUES (%s, %s, %s);
        """

        with self.connection.cursor() as cursor:
            for item in indexes:
                cursor.execute(query, (
                    table_id,
                    item.get("index_name"),
                    item.get("index_definition")
                ))

    def _save_relationships(self, table_id, relationships):
        query = """
            INSERT INTO metadata.relationships (
                table_id, constraint_name, source_column,
                target_schema, target_table, target_column
            )
            VALUES (%s, %s, %s, %s, %s, %s);
        """

        with self.connection.cursor() as cursor:
            for item in relationships:
                cursor.execute(query, (
                    table_id,
                    item.get("constraint_name"),
                    item.get("source_column"),
                    item.get("target_schema"),
                    item.get("target_table"),
                    item.get("target_column")
                ))
