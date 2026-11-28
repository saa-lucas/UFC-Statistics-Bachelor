# Digital Journalism: Reading Retention, Device and Traffic Volume

**Modelagem da retenção de leitura em portais de notícias por regressão linear múltipla e ANCOVA**

Study of the **association** between pageview volume, access device (Mobile/Desktop) and mean reading time per pageview in three Brazilian news portals: **UOL, G1 and Estadão**.

Developed initially for **CC0290 – Regression Models I** at the Federal University of Ceará (UFC), taught by **Prof. Dr. Rafael Bráz Azevedo Farias**. The methodology was subsequently reviewed and extended for a scientific poster presented at the **VII Colóquio de Matemática da Região Nordeste**, Recife, November 23–27, 2026.

> **Research status:** Observational and exploratory. Results describe associations, not causal effects. The original class presentation and notebook are retained as historical course materials, **not as the definitive scientific interpretation**.

## Da disciplina ao Colóquio | From coursework to conference

Este projeto começou na disciplina **CC0290 – Modelos de Regressão I**, do Bacharelado em Estatística da **Universidade Federal do Ceará (UFC)**, ministrada pelo **Prof. Dr. Rafael Bráz Azevedo Farias**. A proposta inicial era analisar, com regressão linear múltipla e ANCOVA, a relação entre o volume de visualizações e a retenção média de leitura em UOL, G1 e Estadão, considerando acessos Mobile e Desktop.

O trabalho original foi desenvolvido por **Pedro Lucas Rodrigues de Oliveira Sá, Raquel Queiroz da Silva e Wagner Mendes Crispim**, com apresentação em formato de *pitch* na disciplina. O [material apresentado na disciplina](Apresentacao_Pitch.pdf), o [relatório técnico](Relatorio_Tecnico.pdf) e o [notebook original](Analise_Retencao_Comscore.ipynb) permanecem no repositório como registro dessa etapa.

Mais tarde, a pesquisa foi revisitada e ampliada para o **VII Colóquio de Matemática da Região Nordeste**, realizado em **Recife (PE), de 23 a 27 de novembro de 2026**. Nessa etapa, **Pedro Lucas Rodrigues de Oliveira Sá e Wagner Mendes Crispim**, sob orientação do Prof. Rafael, assinaram o pôster **“Modelagem da retenção de leitura em portais de notícias por regressão linear múltipla e ANCOVA”**. A apresentação comparou a ANCOVA aditiva original (**M0**) com uma especificação que permite inclinações distintas para o volume por portal (**M1**) e discutiu limites de interpretação dos resultados.

- [Resumo submetido ao Colóquio](assets/resumo-coloquio.pdf)
- [Registro da participação e fotos no LinkedIn](https://lnkd.in/p/du_GWH7P)
- [Informações sobre o evento](https://sbm.org.br/coloquio-nordeste-7/)

**Organização do acervo:** os documentos da disciplina representam a versão inicial; a análise e a documentação revisadas representam o desenvolvimento posterior. O pôster apresentado é um registro histórico da comunicação científica, inclusive de valores que foram verificados novamente após o evento. Essas etapas não devem ser confundidas com uma única versão final.

---

## People and credits

- **Pedro Lucas Rodrigues de Oliveira Sá:** data analysis and model diagnostics; coauthor of the colloquium poster.
- **Wagner Mendes Crispim:** methodology and modeling; coauthor of the colloquium poster.
- **Raquel Queiroz da Silva:** pitch and visual communication in the original course project.
- **Scientific advisor:** Prof. Dr. Rafael Bráz Azevedo Farias.

The participation certificate documents attendance at the event (35 hours). The poster documents the scientific work presented; these are distinct records.

## Data and research question

The data contain **72 monthly aggregated records**: 3 portals × 2 devices × 12 months, April 2025 through March 2026. The data were tabulated from Comscore audience reports for the course research; public research use was authorized by the team.

- **Response, Y:** mean reading time per pageview, in **minutes per visualization** (operational proxy for reading retention, **not** a retention rate or a validated unique-person engagement measure).
- **Volume, V:** pageviews measured in **millions**; these are **not counts of unique people**.
- **Device, M:** Mobile = 1; Desktop = 0.
- **Portal, J:** UOL, G1 or Estadão. Estadão is the reference category in the integrated models.

**Research question:** How are device type and pageview volume associated with reading retention, and does the volume association differ across portals?

## Analysis: original model and methodological extension

The course project included separate OLS regressions for each portal and a pooled additive ANCOVA. The poster adds a portal-by-volume interaction.

**M0 — pooled additive ANCOVA (common volume slope):**

`Y ~ V + M + C(J)`

**M1 — ANCOVA with portal-specific volume slopes:**

`Y ~ V * C(J) + M`

Both models include portal effects and a common coefficient for Mobile vs Desktop. Only M1 permits **different volume slopes across portals**. Neither model includes a month effect; descriptive trends through the year do not establish statistically adjusted seasonality.

### Reproduced model comparison

The following values were independently recomputed from the CSV in this repository by ordinary least squares. The RMSE is calculated as `sqrt(SSR / 72)` (**within-sample**, not out-of-sample prediction error).

| Metric | M0 (additive) | M1 (volume × portal) |
|:--|--:|--:|
| Adjusted R² | 0.8249 | 0.9305 |
| Within-sample RMSE (minutes/pageview) | 0.1198 | 0.0744 |
| AIC | -91.19 | -155.88 |

The classical **two-model** comparison, recalculated from the shared CSV via `anova_lm(m0, m1)`, is **F(2, 65) = 51.87, p < 0.001**. **Important correction:** the printed conference poster reports **F = 53.33**. We traced this difference to computing `anova_lm(m0, m1, m2)` with a third, more complex model **M2**: that three-model table uses the residual variance from M2 for the displayed M0→M1 comparison. It therefore does **not** give the direct two-model F(2,65) test. The R², RMSE and AIC values of M0 and M1 agree with the CSV. This numeric correction does not affect the broad within-sample comparison, but classical F-test inference remains conditional on assumptions that may fail.

### Descriptive findings and M1 slopes

- The Mobile category had higher mean minutes per pageview than Desktop in all three portals. In **34 of 36** matched portal–month comparisons, the observed Mobile value was higher.
- M1 estimates a **negative volume slope in Estadão**, about **-0.00409 minutes/pageview per additional million pageviews**, conditional on the modeled device term.
- M1 estimates **small positive volume slopes** for G1 and UOL; their individual slope tests are **not significant at 5% with HC3 robust standard errors**.
- A higher Mobile mean does **not** establish that using a mobile device causes higher retention. Volume and device are highly entangled, including a lack of overlap in observed volume ranges within each portal.

## Statistical diagnostics and limitations

**Multicollinearity and support.** In portal-specific models with volume and device, VIF values are approximately **44.51 (UOL), 19.65 (G1), and 3.29 (Estadão)**. The observed pageview-volume ranges of Mobile and Desktop do **not** overlap within any portal. A lower VIF does not make Estadão a causal control group, and pooling the data into ANCOVA **does not automatically remove collinearity or identify device effects**.

**Heteroskedasticity.** In M1, the Breusch–Pagan test gives **p ≈ 0.00067**, suggesting nonconstant residual variance. **HC3** estimates heteroskedasticity-robust coefficient standard errors; it does not alter OLS fitted coefficients or fix data limitations.

**Temporal dependence.** The records form six short monthly series (portal × device), each with 12 observations. The exploratory Durbin–Watson diagnostics suggest possible autocorrelation. **HC3 does not account for serial correlation**, so hypothesis tests and confidence intervals must remain tentative.

**Prediction and interpretation.** AIC, R² and RMSE above measure fit **on the same observations used to estimate the models**. The data do not establish causal or business-policy effects, nor do they demonstrate that the models generalize to future months.

## Reproducibility

Files in this folder:

| File | Purpose |
|:--|:--|
| `Comscores_UOL_G1_Estadão.csv` | Authorized aggregated monthly data (72 observations). |
| **`analise_revisada.py`** | Reproducible M0/M1 comparisons, HC3 coefficient tests and diagnostics; **start here**. |
| `Analise_Retencao_Comscore.ipynb` | Original course analysis notebook (historical record; contains interpretations superseded by this README). |
| `Apresentacao_Pitch.pdf` | Original course pitch (historical record; **not the updated conference analysis**). |
| `Relatorio_Tecnico.pdf` | Course technical report (historical record). |
| `assets/` | Original figures and accepted colloquium abstract. |

Run the updated analysis from this folder (Python 3):

```bash
python -m pip install numpy pandas statsmodels patsy
python analise_revisada.py
```

The latest conference poster is being retained as a separate record. **Its printed nested F statistic is flagged for correction above.** Do not treat it as a substitute for the executable analysis.

## Event

**VII Colóquio de Matemática da Região Nordeste**, Recife, Pernambuco, November 23–27, 2026. Poster title: *Modelagem da retenção de leitura em portais de notícias por regressão linear múltipla e ANCOVA*.

The original submission and course deliverables are part of the project's history; the current analysis and disclosures reflect subsequent methodological review.

[Event information](https://sbm.org.br/coloquio-nordeste-7/) · [Colloquium abstract](assets/resumo-coloquio.pdf)

## Scope of the revision

This README corrects overstatements in the initial project narrative, including claims that ANCOVA **solved multicollinearity**, that Estadão provided a **natural causal control group**, that normality tests **validated the full model**, or that observational associations **proved device-driven retention or investment outcomes**. Those statements are not supported by the available analysis.

**Original documents are preserved for transparency**, and the new script is intended to provide an auditable computational point of reference.
