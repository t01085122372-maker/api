import urllib.request
import json
import tkinter as tk
from tkinter import font as tkfont

# OpenWeatherMap에서 발급받은 개인 키를 입력해 주세요
MY_API_KEY = "Enter your API key here"
TARGET_CITY = "Seoul"

def refresh_weather_data():
    # 날씨 정보를 가져올 주소 설정
    request_url = f"https://api.openweathermap.org/data/2.5/weather?q={TARGET_CITY}&appid={MY_API_KEY}&units=metric"
    
    try:
        with urllib.request.urlopen(request_url) as response:
            raw_data = response.read()
            parsed_data = json.loads(raw_data)
            
            # 온도와 습도 데이터 추출
            current_temp = parsed_data["main"]["temp"]
            current_humi = parsed_data["main"]["humidity"]
            
            # 화면에 표시될 텍스트 형식 지정
            display_text = f"{current_temp:.1f}℃  |  {current_humi}%"
            info_label.config(text=display_text)
            
    except Exception as error:
        info_label.config(text="데이터 연결 오류")

    # 60초 후에 다시 실행되도록 설정
    main_window.after(60000, refresh_weather_data)

# 메인 창 설정 시작
main_window = tk.Tk()
main_window.title("실시간 기상 정보")
main_window.geometry("400x120")
main_window.resizable(False, False)

# 폰트와 라벨 배치
custom_font = tkfont.Font(family="Malgun Gothic", size=30, weight="bold")
info_label = tk.Label(main_window, text="불러오는 중...", font=custom_font, fg="#2c3e50")
info_label.pack(expand=True)

# 처음 실행 시 데이터 호출
refresh_weather_data()

# 창 유지
main_window.mainloop()