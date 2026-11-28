"""
Reprodução da análise de retenção de leitura (UOL, G1 e Estadão).

Dados mensais agregados: 3 portais x 2 dispositivos x 12 meses = 72 linhas.
M0: ANCOVA aditiva com inclinação de volume comum.
M1: ANCOVA com interação entre volume e portal.
Inferências de modelos lineares são associativas, não causais.

Uso:
    pip install pandas numpy statsmodels patsy
    python analise_revisada.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson
from patsy import dmatrices


HERE = Path(__file__).resolve().parent
CSV = HERE / "Comscores_UOL_G1_Estadão.csv"
MESES = [
    "abril", "maio", "junho", "julho", "agosto", "setembro",
    "outubro", "novembro", "dezembro", "janeiro", "fevereiro", "março",
]


def ler_dados():
    df = pd.read_csv(CSV, dtype=str)
    df["Retencao_Leitura"] = (
        df["Retencao (Y)"].str.replace(",", ".", regex=False).astype(float)
    )
    df["Total_Views_Milhoes"] = (
        df["Total_Views (X1)"].str.replace(".", "", regex=False).astype(float) / 1e6
    )
    df["Mobile_Dummy"] = pd.to_numeric(df["Mobile_Dummy (X3)"])
    df["Month"] = pd.Categorical(df["Month (X2)"], categories=MESES, ordered=True)

    assert len(df) == 72, "Esperadas 72 observações mensais."
    assert set(df["Jornal"]) == {"UOL", "G1", "Estadao"}
    assert set(df["Dispositivo"]) == {"Mobile", "Desktop"}
    assert not df[["Jornal", "Dispositivo", "Month"]].duplicated().any()
    assert df[["Retencao_Leitura", "Total_Views_Milhoes"]].notna().all().all()
    assert (df["Mobile_Dummy"] == df["Dispositivo"].eq("Mobile").astype(int)).all()
    return df


def main():
    df = ler_dados()
    print("Observações:", len(df))
    print("\nMédias por portal e dispositivo (minutos por visualização):")
    print(df.groupby(["Jornal", "Dispositivo"], observed=True)["Retencao_Leitura"].mean().round(3))

    f0 = "Retencao_Leitura ~ Total_Views_Milhoes + Mobile_Dummy + C(Jornal)"
    f1 = "Retencao_Leitura ~ Total_Views_Milhoes*C(Jornal) + Mobile_Dummy"
    m0 = smf.ols(f0, df).fit()
    m1 = smf.ols(f1, df).fit()
    m1_hc3 = smf.ols(f1, df).fit(cov_type="HC3")

    print("\nComparação M0 x M1 (medidas no conjunto utilizado no ajuste):")
    tab = pd.DataFrame({
        "Modelo": ["M0", "M1"],
        "R2_ajustado": [m0.rsquared_adj, m1.rsquared_adj],
        "RMSE": [np.sqrt(m0.ssr / m0.nobs), np.sqrt(m1.ssr / m1.nobs)],
        "AIC": [m0.aic, m1.aic],
    })
    print(tab.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print("\nTeste F clássico (modelos aninhados; pressupostos podem falhar):")
    print(anova_lm(m0, m1).to_string())

    print("\nInclinações por portal com erros-padrão HC3 (minutos por milhão de views):")
    expressoes = {
        "Estadao": "Total_Views_Milhoes = 0",
        "G1": "Total_Views_Milhoes + Total_Views_Milhoes:C(Jornal)[T.G1] = 0",
        "UOL": "Total_Views_Milhoes + Total_Views_Milhoes:C(Jornal)[T.UOL] = 0",
    }
    for portal, exp in expressoes.items():
        teste = m1_hc3.t_test(exp)
        print(f"{portal}: inclinacao={float(teste.effect):+.7f}; "
              f"EP_HC3={float(teste.sd):.7f}; p_HC3={float(teste.pvalue):.6f}")

    bp = het_breuschpagan(m1.resid, m1.model.exog)
    print(f"\nBreusch-Pagan em M1: LM={bp[0]:.4f}; p={bp[1]:.6f}")
    print("\nVIF por portal (modelo individual: volume + dispositivo):")
    for portal in ["UOL", "G1", "Estadao"]:
        sub = df[df["Jornal"] == portal].copy()
        _, X = dmatrices(
            "Retencao_Leitura ~ Total_Views_Milhoes + Mobile_Dummy",
            data=sub, return_type="dataframe"
        )
        v = variance_inflation_factor(X.values, list(X.columns).index("Mobile_Dummy"))
        faixas = sub.groupby("Dispositivo")["Total_Views_Milhoes"].agg(["min", "max"])
        print(f"{portal}: VIF={v:.2f} | faixas de visualizações (milhões):\n{faixas}")

    print("\nDurbin-Watson exploratório nos resíduos por série (12 meses cada):")
    df_res = df.assign(residuo=m1.resid)
    for (portal, dispositivo), sub in df_res.groupby(["Jornal", "Dispositivo"]):
        dw = durbin_watson(sub.sort_values("Month")["residuo"])
        print(f"{portal}/{dispositivo}: DW={dw:.3f}")

    print("\nAtenção: HC3 não corrige dependência temporal; volumes de Mobile/ Desktop")
    print("não se sobrepõem dentro de cada portal. Resultados não são causais.")


if __name__ == "__main__":
    main()
