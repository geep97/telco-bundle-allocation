
import pyodbc


SERVER = r"(localdb)\MSSQLLocalDB"
DATABASE = "telco_platform"


def get_connection(database=DATABASE, autocommit=False):

    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return pyodbc.connect(
        connection_string,
        autocommit=autocommit
    )
