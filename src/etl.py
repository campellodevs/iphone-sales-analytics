import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

# =========================
# CONFIGURAÇÃO DE CAMINHOS
# =========================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "iphone_sales_dataset.csv"

PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "iphone_sales_clean.csv"

REPORTS_DIR = BASE_DIR / "data" / "reports"
FEBRUARY_REPORT_PATH = REPORTS_DIR / "february_sales_report.csv"
MONTHLY_SUMMARY_PATH = REPORTS_DIR / "monthly_sales_summary.csv"
KPI_SUMMARY_PATH = REPORTS_DIR / "kpi_summary.csv"


# =========================
# EXTRACT
# =========================

def extract_data(file_path: Path) -> pd.DataFrame:
    """
    Lê o arquivo CSV bruto.
    """
    if not file_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

    df = pd.read_csv(file_path)

    print("Dados extraídos com sucesso.")
    print(f"Linhas brutas: {df.shape[0]} | Colunas: {df.shape[1]}")

    return df


# =========================
# VALIDATION
# =========================

def validate_columns(df: pd.DataFrame) -> None:
    """
    Valida se as colunas necessárias existem no dataset.
    """

    required_columns = {
        "order_id",
        "customer_name",
        "country",
        "iphone_model",
        "storage",
        "color",
        "quantity",
        "price",
        "sale_date",
        "payment_method"
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(f"Colunas ausentes no dataset: {missing_columns}")


# =========================
# TRANSFORM
# =========================

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa, padroniza e enriquece os dados.
    """

    df = df.copy()

    original_rows = df.shape[0]

    # Padronizar nomes das colunas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    validate_columns(df)

    # Remover duplicados
    df = df.drop_duplicates()

    rows_after_duplicates = df.shape[0]

    # Converter data
    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

    # Garantir tipos numéricos
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Remover linhas com dados essenciais nulos
    df = df.dropna(subset=[
        "order_id",
        "country",
        "iphone_model",
        "quantity",
        "price",
        "sale_date",
        "payment_method"
    ])

    # Remover registros inválidos
    df = df[(df["quantity"] > 0) & (df["price"] > 0)]

    # Criar colunas analíticas
    df["total_revenue"] = df["quantity"] * df["price"]
    df["year"] = df["sale_date"].dt.year
    df["month"] = df["sale_date"].dt.month
    df["month_name"] = df["sale_date"].dt.month_name()
    df["quarter"] = df["sale_date"].dt.quarter
    df["year_month"] = df["sale_date"].dt.to_period("M").astype(str)

    # Padronizar textos
    text_columns = [
        "customer_name",
        "country",
        "iphone_model",
        "storage",
        "color",
        "payment_method"
    ]

    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()

    # Ordenar base geral por data
    df = df.sort_values(by="sale_date", ascending=True)

    # Reordenar colunas
    df = df[
        [
            "order_id",
            "customer_name",
            "country",
            "iphone_model",
            "storage",
            "color",
            "quantity",
            "price",
            "total_revenue",
            "sale_date",
            "year",
            "month",
            "month_name",
            "quarter",
            "year_month",
            "payment_method"
        ]
    ]

    print("Dados transformados com sucesso.")
    print(f"Linhas originais: {original_rows}")
    print(f"Linhas após remover duplicados: {rows_after_duplicates}")
    print(f"Linhas finais tratadas: {df.shape[0]}")

    return df


# =========================
# LOAD
# =========================

def load_data(df: pd.DataFrame, output_path: Path) -> None:
    """
    Salva o arquivo tratado.
    """

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Arquivo salvo em: {output_path}")

    engine = create_engine("sqlite:///iphone_sales.db")

    df.to_sql(
        "sales",
        con=engine,
        if_exists="replace",
        index=False
    )

print("Banco SQLite atualizado com sucesso.")

# =========================
# REPORTS
# =========================

def generate_february_report(df: pd.DataFrame, output_path: Path) -> None:
    """
    Gera relatório somente com vendas de fevereiro,
    ordenadas em ordem crescente pela data da venda.
    """

    february_sales = df[df["month"] == 2].sort_values(
        by="sale_date",
        ascending=True
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    february_sales.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("Relatório de fevereiro gerado com sucesso.")
    print(f"Linhas no relatório de fevereiro: {february_sales.shape[0]}")
    print(f"Arquivo salvo em: {output_path}")


def generate_monthly_summary(df: pd.DataFrame, output_path: Path) -> None:
    """
    Gera um resumo mensal para comparação no Power BI.
    """

    monthly_summary = (
        df.groupby(["year", "month", "month_name", "year_month"], as_index=False)
        .agg(
            total_orders=("order_id", "nunique"),
            total_quantity=("quantity", "sum"),
            total_revenue=("total_revenue", "sum"),
            average_ticket=("total_revenue", "mean")
        )
        .sort_values(by=["year", "month"], ascending=True)
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    monthly_summary.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("Resumo mensal gerado com sucesso.")
    print(f"Arquivo salvo em: {output_path}")


def generate_kpi_summary(df: pd.DataFrame, output_path: Path) -> None:
    """
    Gera um resumo geral de KPIs para análise rápida.
    """

    total_revenue = df["total_revenue"].sum()
    february_revenue = df.loc[df["month"] == 2, "total_revenue"].sum()

    kpi_summary = pd.DataFrame({
        "metric": [
            "total_revenue",
            "february_revenue",
            "february_share",
            "total_orders",
            "total_quantity",
            "average_ticket"
        ],
        "value": [
            total_revenue,
            february_revenue,
            february_revenue / total_revenue if total_revenue > 0 else 0,
            df["order_id"].nunique(),
            df["quantity"].sum(),
            df["total_revenue"].mean()
        ]
    })

    output_path.parent.mkdir(parents=True, exist_ok=True)

    kpi_summary.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("Resumo de KPIs gerado com sucesso.")
    print(f"Arquivo salvo em: {output_path}")


# =========================
# PIPELINE
# =========================

def run_pipeline() -> None:
    """
    Executa o pipeline completo:
    Extract → Transform → Load → Reports.
    """

    print("Iniciando pipeline ETL...")

    df_raw = extract_data(RAW_DATA_PATH)

    df_clean = transform_data(df_raw)

    load_data(df_clean, PROCESSED_DATA_PATH)

    generate_february_report(df_clean, FEBRUARY_REPORT_PATH)

    generate_monthly_summary(df_clean, MONTHLY_SUMMARY_PATH)

    generate_kpi_summary(df_clean, KPI_SUMMARY_PATH)

    print("Pipeline finalizado com sucesso.")


if __name__ == "__main__":
    run_pipeline()