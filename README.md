# Прогноз покупок с учетом промо

Прогнозируем покупки 500 товаров на следующую неделю. Считаем единицы, купленные участниками панели во всех магазинах.

[Ноутбук](forecast.ipynb) | [Презентация PDF](presentation.pdf) | [Презентация PPTX](presentation.pptx)

## Результаты

В исходном ноутбуке LightGBM с промопланом дал WAPE 31,04% на неделях 92-101. У медианы за четыре недели WAPE составила 42,48%.

Отдельно проверили вклад промо на CatBoost за недели 81-101. Без промо WAPE составила 40,10%, с промо 32,68%. Для прогноза с промо план акций нужен до начала недели.

Недели 92-101 уже использовались в анализе, поэтому независимой тестовой оценки пока нет. Сравнение ошибок показывает пользу признаков для прогноза и не доказывает влияние акций на покупки.

## Как запустить

Нужен Python 3.13. На macOS для LightGBM установите OpenMP: `brew install libomp`.

```bash
git clone https://github.com/yaroslavlikh/retail-promo-forecast.git
cd retail-promo-forecast
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python download_data.py
python -m jupyter lab forecast.ipynb
```

Скрипт скачает данные [The Complete Journey](https://github.com/bltap-plmarket/dunnhumby-complete-journey/releases/tag/v1.0-data). Если они уже есть, положите `transaction_data.csv`, `product.csv` и `causal_data.csv` в папку `data`.

Откройте ноутбук в Jupyter и выберите Run All. В нем находятся подготовка данных, эксперименты, SHAP, LIME и выводы.

## Команда

- Ярик: признаки, обучение и настройка моделей, сравнение качества.
- Вадим: подготовка данных, графики и анализ аномалий.
- Степа: интерпретация моделей с помощью SHAP и LIME, анализ ошибок.

Выводы, презентацию и оформление сделали вместе.

При подготовке признаков использовали [код Daksh Jain](https://github.com/dakshjain19/retail-demand-forecasting) по [лицензии MIT](LICENSE-Daksh-Jain.txt).
