# Прогноз покупок с учетом промо

Прогнозируем покупки 500 товаров на следующую неделю. Считаем единицы, купленные участниками панели во всех магазинах

## Результаты

В исходном ноутбуке LightGBM с промопланом дал WAPE 31,04% на неделях 92-101. У медианы за четыре недели WAPE составила 42,48%.

Отдельно проверили вклад промо на CatBoost за недели 81-101. Без промо WAPE составила 40,10%, с промо 32,68%. Для прогноза с промо план акций нужен до начала недели.

## Как запустить

```bash
git clone https://github.com/yaroslavlikh/retail-promo-forecast.git
cd retail-promo-forecast
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab forecast.ipynb
```

Скачайте https://github.com/bltap-plmarket/dunnhumby-complete-journey/releases/tag/v1.0-data): `transaction_data.csv`, `product.csv` и `causal_data.csv` в папку `data` рядом с ноутбуком.

## Команда

- Ярик: признаки, обучение и настройка моделей, сравнение качества.
- Вадим: подготовка данных, графики и анализ аномалий.
- Степа: интерпретация моделей с помощью SHAP и LIME, анализ ошибок.

Выводы, презентацию и оформление сделали вместе.

