import streamlit as st

st.title("Weather Predictor 🌦️")

st.write(
    "Enter past morning temperatures and whether it rained "
    "that evening. The model will predict today's evening weather."
)

# Number of past days
days = st.number_input(
    "Enter number of past days",
    min_value=2,
    max_value=100,
    value=5,
    step=1
)

temperatures = []
rain = []

st.subheader("Past Weather Data 📊")

for i in range(days):
    col1, col2 = st.columns(2)

    with col1:
        temp = st.number_input(
            f"Day {i + 1} temperature (°C)",
            key=f"temp_{i}"
        )

    with col2:
        result = st.selectbox(
            f"Did it rain on Day {i + 1}?",
            ["No", "Yes"],
            key=f"rain_{i}"
        )

    temperatures.append(temp)

    if result == "Yes":
        rain.append(1)
    else:
        rain.append(0)


st.subheader("Today's Temperature 🌡️")

today = st.number_input(
    "Enter today's morning temperature (°C)",
    key="today"
)


if st.button("Predict Evening Weather 🔮"):

    temp_average = sum(temperatures) / days
    rain_average = sum(rain) / days

    numerator = 0
    denominator = 0

    for i in range(days):
        numerator += (
            (temperatures[i] - temp_average)
            * (rain[i] - rain_average)
        )

        denominator += (
            temperatures[i] - temp_average
        ) ** 2

    if denominator == 0:
        st.error(
            "All temperatures are the same. "
            "Linear regression cannot calculate a slope."
        )

    else:
        slope = numerator / denominator

        intercept = (
            rain_average
            - slope * temp_average
        )

        prediction = (
            slope * today
            + intercept
        )

        st.divider()

        st.subheader("Calculation Results 📈")

        if prediction >= 0.5:
            st.success(
                "It is likely to rain in the evening! 🌧️"
            )
        else:
            st.info(
                "It is likely to be sunny in the evening ☀️"
    )
