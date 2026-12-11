# PUM2 RNA-binding — EDA и модель энергии связывания

Проект по анализу специфичности человеческого РНК-связывающего белка **PUM2**
на данных RNA-MaP. Цель — исследовать ландшафт связывания и построить
количественную модель `ΔΔG` от последовательности РНК (мотив/энергетическую
модель).

## Данные

Исходник: `data/1-s2.0-S1097276519302825-mmc4.xlsx` — supplementary `mmc4` к
работе:

> Jarmoskaite I., Denny S.K., Vaidyanathan P.P., et al. *A Quantitative and
> Predictive Model for RNA Binding by Human Pumilio Proteins.* Molecular Cell
> 74(5):966–981.e18 (2019). DOI: [10.1016/j.molcel.2019.04.012](https://doi.org/10.1016/j.molcel.2019.04.012)

Таблица содержит 5 206 сконструированных РНК и измеренные равновесные
энергии связывания (`ΔG`, `ΔΔG`) для PUM2 (25 °C и 37 °C), PUM1 и mutPUM1.
Подробное описание — в `docs/data_overview.md`.

## Быстрый старт

```bash
pip install -r requirements.txt
python -m src.prepare_data
```

Скрипт читает `.xlsx`, валидирует инварианты и собирает
`data/processed/pum2_binding.csv` (tidy-таблица) и
`data/processed/pum2_p2_model.csv` (model-ready матрица для 8-нт регистра P2).

```python
import pandas as pd

df = pd.read_csv("data/processed/pum2_binding.csv")
print(df.shape)
print(df[["construct_name", "kernel_seq", "pum2_ddg_25c"]].head())
```

## Структура

| Путь | Назначение |
|---|---|
| `data/` | исходные данные (read-only) |
| `data/processed/` | воспроизводимые производные таблицы |
| `src/prepare_data.py` | перекодирование и валидация |
| `docs/data_overview.md` | описание листов, колонок и соглашений |
| `notebooks/` | EDA и моделирование |

## Дальнейшие шаги

1. EDA: распределения `ΔΔG`, пропуски, баланс sublibraries, корреляции реплик.
2. Позиционные частоты / sequence logo для 8-нт регистра PUM2.
3. Аддитивная модель `ΔΔG = Σ β_{pos,base}` с effect-coding от консенсуса.
4. Честная валидация с группировкой по последовательностям/scaffold.
5. Сравнение с моделью статьи и анализ остатков.
