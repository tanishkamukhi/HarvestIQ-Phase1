from pathlib import Path

import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
SQL_DIR = PROJECT_DIR / "sql"
DATABASE_PATH = PROJECT_DIR / "data" / "processed" / "harvestiq.duckdb"


def main():
    csv_files = sorted(RAW_DIR.glob("SCGP_kapas_*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No SCGP_kapas_*.csv files found in {RAW_DIR}")

    sql_files = sorted(SQL_DIR.glob("[0-9][0-9]_*.sql"))
    if not sql_files:
        raise FileNotFoundError(f"No numbered SQL build files found in {SQL_DIR}")

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(DATABASE_PATH))
    try:
        csv_paths = [str(path.resolve()) for path in csv_files]
        con.execute(
            """CREATE OR REPLACE TABLE raw_transactions AS
               SELECT * FROM read_csv(
                   ?, header = true, all_varchar = true,
                   union_by_name = true, filename = true
               )""",
            [csv_paths],
        )
        raw_rows = con.execute(
            "SELECT COUNT(*) FROM raw_transactions"
        ).fetchone()[0]

        print(f"Loaded raw_transactions: {raw_rows} rows from {len(csv_files)} files")
        for sql_file in sql_files:
            con.execute(sql_file.read_text(encoding="utf-8"))
            print(f"Executed {sql_file.relative_to(PROJECT_DIR)}")

        for table_name in ("clean_transactions", "transaction_measures"):
            row_count = con.execute(
                f'SELECT COUNT(*) FROM "{table_name}"'
            ).fetchone()[0]
            if row_count != raw_rows:
                raise RuntimeError(
                    f"{table_name} has {row_count} rows; expected {raw_rows}"
                )
            print(f"Built {table_name}: {row_count} rows")

        print(f"DuckDB build complete: {DATABASE_PATH}")
    finally:
        con.close()


if __name__ == "__main__":
    main()
