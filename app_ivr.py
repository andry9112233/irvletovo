import streamlit as st

st.set_page_config(
    page_title="Оценка инвестиционной привлекательности квартиры",
    layout="wide"
)

st.title("Инвестиционный анализ квартиры в Москве")
st.write(
    "Прототип веб-сервиса для оценки инвестиционной привлекательности квартиры "
    "на рынке аренды Москвы."
)

rent_rates = {
    "ЦАО": 2500,
    "ЗАО": 1900,
    "САО": 1700,
    "ЮЗАО": 1800,
    "СВАО": 1500,
    "ЮАО": 1500,
    "ВАО": 1400,
    "ЮВАО": 1350,
    "СЗАО": 1600,
    "Новая Москва": 1200
}

repair_coeff = {
    "Без ремонта": 0.85,
    "Обычный ремонт": 1.00,
    "Хороший ремонт": 1.15,
    "Дизайнерский ремонт": 1.30
}

st.header("1. Введите данные квартиры")

col1, col2 = st.columns(2)

with col1:
    district = st.selectbox("Округ Москвы", list(rent_rates.keys()))
    area = st.number_input("Площадь квартиры, м²", min_value=10.0, max_value=300.0, value=45.0)
    rooms = st.number_input("Количество комнат", min_value=1, max_value=6, value=2)
    floor = st.number_input("Этаж", min_value=1, max_value=100, value=5)

with col2:
    purchase_price = st.number_input("Цена покупки квартиры, ₽", min_value=1000000, value=12000000, step=500000)
    repair = st.selectbox("Состояние ремонта", list(repair_coeff.keys()))

    if repair == "Без ремонта":
        initial_expenses = st.number_input(
            "Стоимость ремонта и подготовки квартиры, ₽",
            min_value=0,
            value=1500000,
            step=100000
        )
    else:
        initial_expenses = st.number_input(
            "Первоначальные расходы на мебель, технику и оформление, ₽",
            min_value=0,
            value=300000,
            step=50000
        )

    monthly_expenses = st.number_input("Ежемесячные расходы, ₽", min_value=0, value=7000, step=1000)
    vacancy_months = st.slider("Ожидаемый простой в год, месяцев", 0, 4, 1)

st.header("2. Расчёт показателей")

estimated_rent = area * rent_rates[district] * repair_coeff[repair]

total_initial_investment = purchase_price + initial_expenses

gross_annual_income = estimated_rent * 12
effective_annual_income = estimated_rent * (12 - vacancy_months)
annual_expenses = monthly_expenses * 12
net_annual_income = effective_annual_income - annual_expenses

gross_yield = gross_annual_income / total_initial_investment * 100
net_yield = net_annual_income / total_initial_investment * 100

if net_annual_income > 0:
    payback_period = total_initial_investment / net_annual_income
else:
    payback_period = None

if net_yield >= 6:
    attractiveness = "Высокая"
elif net_yield >= 4:
    attractiveness = "Средняя"
else:
    attractiveness = "Низкая"

if vacancy_months >= 3 or net_yield < 3:
    risk_level = "Высокий"
elif vacancy_months >= 2 or net_yield < 5:
    risk_level = "Средний"
else:
    risk_level = "Низкий"

col3, col4, col5 = st.columns(3)

col3.metric("Оценочная аренда в месяц", f"{estimated_rent:,.0f} ₽".replace(",", " "))
col3.metric("Валовая доходность", f"{gross_yield:.2f}%")

col4.metric("Чистая доходность", f"{net_yield:.2f}%")
if payback_period:
    col4.metric("Срок окупаемости", f"{payback_period:.1f} лет")
else:
    col4.metric("Срок окупаемости", "не рассчитывается")

col5.metric("Инвестиционная привлекательность", attractiveness)
col5.metric("Уровень риска", risk_level)

st.subheader("Подробные показатели")

st.write(f"Цена покупки: **{purchase_price:,.0f} ₽**".replace(",", " "))
st.write(f"Первоначальные расходы: **{initial_expenses:,.0f} ₽**".replace(",", " "))
st.write(f"Общий объём вложений: **{total_initial_investment:,.0f} ₽**".replace(",", " "))
st.write(f"Годовой валовый доход: **{gross_annual_income:,.0f} ₽**".replace(",", " "))
st.write(f"Годовой доход с учётом простоя: **{effective_annual_income:,.0f} ₽**".replace(",", " "))
st.write(f"Годовые расходы: **{annual_expenses:,.0f} ₽**".replace(",", " "))
st.write(f"Чистый годовой доход: **{net_annual_income:,.0f} ₽**".replace(",", " "))


def generate_investment_report():
    if net_yield >= 6:
        yield_comment = "высокий уровень доходности"
        attractiveness_text = "объект выглядит инвестиционно привлекательным"
        recommendation = "квартиру можно рассматривать как перспективный вариант для покупки с целью сдачи в аренду"
    elif net_yield >= 4:
        yield_comment = "средний уровень доходности"
        attractiveness_text = "объект имеет умеренную инвестиционную привлекательность"
        recommendation = "квартиру можно рассматривать для инвестиций, но желательно сравнить её с альтернативными объектами"
    else:
        yield_comment = "низкий уровень доходности"
        attractiveness_text = "объект имеет ограниченную инвестиционную привлекательность"
        recommendation = "покупка квартиры требует осторожности, так как доходность может быть недостаточной"

    if payback_period is None:
        payback_comment = "срок окупаемости не может быть рассчитан, так как чистый годовой доход отрицательный или равен нулю"
        payback_text = "не рассчитывается"
    elif payback_period <= 15:
        payback_comment = "срок окупаемости находится на относительно приемлемом уровне"
        payback_text = f"{payback_period:.1f} лет"
    elif payback_period <= 25:
        payback_comment = "срок окупаемости является длительным, но допустимым для консервативной инвестиции"
        payback_text = f"{payback_period:.1f} лет"
    else:
        payback_comment = "срок окупаемости слишком высокий, что снижает привлекательность объекта"
        payback_text = f"{payback_period:.1f} лет"

    if vacancy_months == 0:
        vacancy_comment = "риск простоя в расчёте отсутствует, что повышает итоговую доходность"
    elif vacancy_months == 1:
        vacancy_comment = "заложен умеренный риск простоя, характерный для рынка долгосрочной аренды"
    elif vacancy_months == 2:
        vacancy_comment = "заложен заметный риск простоя, который снижает чистую доходность объекта"
    else:
        vacancy_comment = "заложен высокий риск простоя, существенно влияющий на инвестиционный результат"

    expense_share = annual_expenses / gross_annual_income * 100 if gross_annual_income > 0 else 0

    if expense_share <= 10:
        expense_comment = "расходы на содержание объекта находятся на низком уровне"
    elif expense_share <= 25:
        expense_comment = "расходы на содержание объекта являются умеренными"
    else:
        expense_comment = "расходы на содержание объекта занимают значительную долю арендного дохода"

    report = f"""
### Инвестиционный отчёт

**Общая оценка:**  
По результатам расчёта {attractiveness_text}. Чистая доходность составляет **{net_yield:.2f}%**, что можно охарактеризовать как {yield_comment}.

**Ключевые показатели:**  
- Цена покупки: **{purchase_price:,.0f} ₽**
- Первоначальные расходы: **{initial_expenses:,.0f} ₽**
- Общий объём вложений: **{total_initial_investment:,.0f} ₽**
- Оценочная месячная аренда: **{estimated_rent:,.0f} ₽**
- Валовая доходность: **{gross_yield:.2f}%**
- Чистая доходность: **{net_yield:.2f}%**
- Срок окупаемости: **{payback_text}**
- Уровень риска: **{risk_level}**

**Пояснение результатов:**  
{payback_comment}. {vacancy_comment}. {expense_comment}.

**Основные риски:**  
1. Простой квартиры между арендаторами.  
2. Возможное снижение рыночной арендной ставки.  
3. Рост расходов на ремонт, обслуживание и коммунальные платежи.  
4. Ошибка в оценке ликвидности объекта из-за различий между районами Москвы.  
5. Недооценка первоначальных расходов на ремонт, мебель, технику и оформление.

**Рекомендация:**  
На основе рассчитанных показателей {recommendation}. Перед принятием решения рекомендуется сравнить объект с аналогичными квартирами в том же районе и проверить актуальные предложения на рынке аренды.

**Ограничения анализа:**  
Расчёт является предварительным и основан на введённых пользователем данных и упрощённой модели оценки аренды. Он не заменяет профессиональную оценку недвижимости, но помогает быстро получить первичное представление об инвестиционном потенциале объекта.
""".replace(",", " ")

    return report


st.header("3. Инвестиционный отчёт")

if st.button("Сформировать инвестиционный отчёт"):
    st.markdown(generate_investment_report())