import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('WEATHER_API_KEY')
st.set_page_config(page_title='weather app',page_icon='😊',layout='wide')
st.title('weather app😂')
st.write('Enter city name and click to search')

city=st.text_input('Enter city name').strip()

API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if (st.button('Fetch weather data') ):
    response=requests.get(API_URL)
    if(response.status_code == 200):
        st.success('weather Data Fetched Successful')
        data=response.json()
        print(data)

        #fetch the weather details in veriable

        temprature=data['main']['temp']
        humidity=data['main']['humidity']
        wind_speed=data['wind']['speed']
        weather=data['weather'][0]['main']
        name=data['name']
        country=data['sys']['country']

        st.subheader(f'weather for {name},{country}')

        c1,c2,c3=st.columns(3)
        c4,c5,c6=st.columns(3)
        c1.metric('Temprature',f'🌡️{temprature}°C')
        c2.metric('Humidity',f'💧{humidity}%')
        c3.metric('Wind Speed',f'💨{wind_speed} m/s')
        c4.metric('Weather', f'🌥️{weather}')
        c5.metric('city', f'🏙️{city}')
        c6.metric('Country',f'🚩{country}')

    else:
        st.error('Invalid City name')