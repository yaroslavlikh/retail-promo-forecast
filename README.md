# Прогноз покупок товаров с учетом рекламных акций

Прогнозируем, сколько единиц каждого из 500 товаров участники панели купят за следующую неделю. Покупки суммируем по всем магазинам.

[Ноутбук и отчет](forecast.ipynb) · [Презентация](presentation.pdf) · [PowerPoint](presentation.pptx)

## Результаты

На неделях 92-101 у LightGBM с промопланом WAPE составила 31,04%, у медианы за четыре недели 42,48%. Это результат исходного запуска. Эти недели мы уже смотрели при проверке гипотез. При повторном запуске результаты могут отличаться.

Вклад промо проверили отдельно на CatBoost за недели 81-101. Без промо WAPE составила 40,10%, с промо 32,68%. Большую часть выигрыша дали наличие записи в календаре и число магазинов с записью. Для такого прогноза план акций нужен до начала недели.

## Запуск

Использовали Python 3.13. На macOS для LightGBM нужен OpenMP (`brew install libomp`).

```bash
git clone https://github.com/yaroslavlikh/retail-promo-forecast.git
cd retail-promo-forecast
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python download_data.py
python -m jupyter lab forecast.ipynb
```

Скрипт скачает [The Complete Journey](https://github.com/bltap-plmarket/dunnhumby-complete-journey/releases/tag/v1.0-data) от dunnhumby. Если данные уже есть, положите `transaction_data.csv`, `product.csv` и `causal_data.csv` в папку `data`.

В Jupyter выберите Run All. Все шаги от подготовки данных до SHAP и LIME находятся в ноутбуке.

## Вклад команды

**Ярик** создал признаки, обучил и настроил модели, сравнил их качество.

**Вадим** подготовил и очистил данные, построил графики, изучил аномалии.

**Степа** в отдельном эксперименте обучил нейросеть с эмбеддингами и сравнил ее с CatBoost.

Выводы, презентацию и оформление проекта сделали вместе.

При подготовке признаков использовали [код Daksh Jain](https://github.com/dakshjain19/retail-demand-forecasting) по [лицензии MIT](LICENSE-Daksh-Jain.txt).
