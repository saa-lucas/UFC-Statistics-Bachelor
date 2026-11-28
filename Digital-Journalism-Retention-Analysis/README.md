<div align="center">

# Digital Journalism: Reading Retention & Audience Volume

**Multiple Linear Regression and ANCOVA | UOL, G1 & Estadão**

**VII Colóquio de Matemática da Região Nordeste · Recife, Brazil · November 23–27, 2026**

[![Python](https://img.shields.io/badge/Python-Analysis-3776AB?logo=python&logoColor=white)](https://colab.research.google.com/drive/1kfK6bkogZKJLR0Ll3SOkLOo5E7sB9Vv9)
[![Statistics](https://img.shields.io/badge/Statistics-Regression%20%26%20ANCOVA-0C3B56)](#research-overview)
[![Event](https://img.shields.io/badge/Academic%20Poster-2026-D8A236)](Poster_VII_Coloquio_2026.pdf)

**[View the conference poster](Poster_VII_Coloquio_2026.pdf)** · **[Participation certificate](Certificado_Participacao_VII_Coloquio_2026.pdf)** · **[Open the analysis in Colab](https://colab.research.google.com/drive/1kfK6bkogZKJLR0Ll3SOkLOo5E7sB9Vv9)**

</div>

---

## From the classroom to the conference

This research began in the **Regression Models I (CC0290)** course during my Statistics degree at the **Federal University of Ceará (UFC)**. What started as a classroom investigation was later revisited, expanded, and presented as a scientific poster at the **VII Colóquio de Matemática da Região Nordeste**.

The conference poster, **“Modelagem da retenção de leitura em portais de notícias por regressão linear múltipla e ANCOVA,”** was presented by **Pedro Lucas Rodrigues de Oliveira Sá** and **Wagner Mendes Crispim**, under the supervision of **Prof. Dr. Rafael Bráz Azevedo Farias**.

The initial classroom version involved **Pedro Lucas Rodrigues de Oliveira Sá**, **Wagner Mendes Crispim**, and **Raquel Queiroz da Silva**. The later conference poster was authored by Pedro Lucas and Wagner.

## Research overview

**Research question:** How are the access device and pageview volume associated with average reading time, and does the volume–retention relationship differ across news portals?

We analyzed **72 aggregated monthly observations**, covering **UOL, G1, and Estadão**, two device categories (**Mobile and Desktop**), and twelve months (**April 2025–March 2026**).

Our response variable is **average reading time per pageview**, measured in minutes. Pageview volume is a measure of traffic, **not a count of unique readers**.

### Exploring the data

<div align="center">

<table>
<tr>
<td align="center" width="50%">
  <img src="assets/Apresentacao_Pitch-08.png" alt="Exploratory scatterplot of reading time and pageview volume" width="100%"><br>
  <sub>Reading time and traffic volume: exploratory view</sub>
</td>
<td align="center" width="50%">
  <img src="assets/Apresentacao_Pitch-07.png" alt="Variance inflation factor diagnostics by news portal" width="100%"><br>
  <sub>Multicollinearity diagnostics (VIF)</sub>
</td>
</tr>
</table>

<sub>Figures from the initial exploratory analysis. The <a href="Poster_VII_Coloquio_2026.pdf">conference poster</a> contains the updated ANCOVA comparison and fitted plots.</sub>

</div>

## Modeling approach

The conference analysis compared two specifications:

| Model | Specification | Main idea |
|:--|:--|:--|
| **M0** | Additive ANCOVA | A common association between traffic volume and reading time across portals |
| **M1** | ANCOVA with volume × portal interaction | Portal-specific volume slopes |

Both models include the access device and news portal as predictors. The interaction in **M1** allows the association with volume to vary between UOL, G1, and Estadão.

### Main results

| Metric | M0 | M1 |
|:--|--:|--:|
| Adjusted R² | 0.8249 | **0.9305** |
| In-sample RMSE | 0.1198 | **0.0744** |
| AIC | −91.19 | **−155.88** |

**M1 provided the better in-sample fit.** Descriptively, Mobile had a higher average reading time per pageview across all three portals. Under M1, the estimated volume slope was negative for Estadão, while the UOL and G1 slopes were small and not statistically significant using HC3 standard errors.

These findings describe **associations, not causal effects**. Multicollinearity, non-overlapping traffic-volume ranges between devices, heteroskedasticity, and possible temporal dependence limit the strength of statistical inference.

## Conference materials

<div align="center">

| 📄 Scientific poster | 🎓 Participation certificate |
|:--:|:--:|
| **[View the poster presented in Recife](Poster_VII_Coloquio_2026.pdf)** | **[View the 35-hour certificate](Certificado_Participacao_VII_Coloquio_2026.pdf)** |

</div>

The poster documents the research presented at the event. The certificate records participation in the colloquium.

📷 **[Photos and personal account of the event on LinkedIn](https://lnkd.in/p/du_GWH7P)**

## Data & code

- **[Dataset (CSV)](Comscores_UOL_G1_Estadão.csv)**: authorized, aggregated monthly audience data.
- **[Google Colab notebook](https://colab.research.google.com/drive/1kfK6bkogZKJLR0Ll3SOkLOo5E7sB9Vv9)**: reorganized analysis notebook, updated after the conference.
- **[Reproducibility script](analise_revisada.py)**: M0/M1 fits and additional statistical diagnostics.

The earlier course project is acknowledged as the starting point. This folder now focuses on **the analysis, poster, and participation records from the colloquium**.

<details>
<summary><strong>Technical note: F-test result</strong></summary>

The poster reports **F(2, 65) = 53.33** for the M0–M1 comparison. Recomputing the **direct two-model** test gives **F(2, 65) ≈ 51.87** (p < 0.001). The original number was obtained from an ANOVA table containing a third model, which used a different residual mean square in the comparison. The poster is preserved as presented; the revised script documents the direct test.

</details>

---

<div align="center">

*Federal University of Ceará (UFC) · Statistics · 2026*

</div>
