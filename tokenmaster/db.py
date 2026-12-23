from sqlalchemy import create_engine

SERVER = "LAPTOP-GKO7HHGP\SQLEXPRESS"   

CONN = (
    f"mssql+pyodbc://@{SERVER}/TokenMaster"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes"
    "&TrustServerCertificate=yes"
)

engine = create_engine(CONN, fast_executemany=True)