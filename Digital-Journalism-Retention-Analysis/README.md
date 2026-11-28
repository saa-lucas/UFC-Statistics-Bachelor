# Retenção de leitura em portais de notícias

**Regressão linear múltipla e ANCOVA | VII Colóquio de Matemática da Região Nordeste (2026)**

Este estudo começou na disciplina de **Modelos de Regressão I**, do Bacharelado em Estatística da Universidade Federal do Ceará (UFC). A partir daquela experiência, retomamos a pesquisa, aprofundamos a análise dos modelos e apresentamos os resultados no **VII Colóquio de Matemática da Região Nordeste**, realizado em Recife, de **23 a 27 de novembro de 2026**.

O trabalho apresentado no evento, **“Modelagem da retenção de leitura em portais de notícias por regressão linear múltipla e ANCOVA”**, foi desenvolvido por **Pedro Lucas Rodrigues de Oliveira Sá** e **Wagner Mendes Crispim**, sob orientação do **Prof. Dr. Rafael Bráz Azevedo Farias**.

## Apresentação no Colóquio

- **[Pôster apresentado no evento (PDF)](Poster_VII_Coloquio_2026.pdf)**
- **[Certificado de participação (PDF, 35 horas)](Certificado_Participacao_VII_Coloquio_2026.pdf)**
- **[Análise em Python no Google Colab](https://colab.research.google.com/drive/1kfK6bkogZKJLR0Ll3SOkLOo5E7sB9Vv9)**
- [Fotos e relato da participação no LinkedIn](https://lnkd.in/p/du_GWH7P)

O pôster é o registro da pesquisa apresentada; o certificado comprova a **participação no evento**, e não, isoladamente, a apresentação do trabalho.

## Sobre a pesquisa

Analisamos **72 registros mensais agregados** de audiência de **UOL, G1 e Estadão**, considerando acessos por **Mobile e Desktop** durante doze meses, de abril de 2025 a março de 2026.

A pergunta que orientou o estudo foi: **como o dispositivo e o volume de visualizações se relacionam com o tempo médio de leitura, e essas associações variam entre os portais?**

Usamos o **tempo médio por visualização (minutos)** como medida operacional de retenção. O volume corresponde à quantidade de visualizações, não ao número de leitores distintos.

Na análise apresentada no Colóquio, comparamos:

- **M0:** ANCOVA aditiva, com uma inclinação comum para o volume nos três portais.
- **M1:** ANCOVA com interação entre volume e portal, permitindo inclinações diferentes em UOL, G1 e Estadão.

O **M1** apresentou melhor ajuste nos dados analisados, com R² ajustado de **0,9305**, contra **0,8249** no M0. Na descrição dos dados, a retenção média foi maior no Mobile nos três portais; no M1, a inclinação estimada do volume foi negativa no Estadão.

Esses achados exigem cautela. O estudo é **observacional e exploratório**: a multicolinearidade, as faixas de volume sem sobreposição entre dispositivos, a heterocedasticidade e a possível dependência entre meses limitam as inferências. **Associação não é causalidade.**

## Dados e código

- [Base de dados utilizada no estudo](Comscores_UOL_G1_Estadão.csv)
- [Notebook da análise apresentada e revisada, no Google Colab](https://colab.research.google.com/drive/1kfK6bkogZKJLR0Ll3SOkLOo5E7sB9Vv9)
- [Script complementar para reproduzir M0, M1 e diagnósticos](analise_revisada.py)

A base foi disponibilizada para uso acadêmico com autorização. O notebook organiza os modelos e os principais resultados em uma apresentação mais direta, sem transformar o projeto em uma nova entrega de disciplina.

### Nota de reprodutibilidade

O pôster apresentado registra **F(2,65) = 53,33** para a comparação dos modelos. No recálculo direto de **M0 contra M1**, o resultado é **F(2,65) ≈ 51,87** (p < 0,001). A diferença decorre da forma como a comparação havia sido extraída de uma tabela ANOVA com três modelos. O pôster foi preservado como documento do evento; o código revisado registra a comparação direta.

---

Este repositório documenta o desenvolvimento de uma pesquisa que nasceu em uma disciplina da graduação e ganhou uma nova etapa com a apresentação no Colóquio.
