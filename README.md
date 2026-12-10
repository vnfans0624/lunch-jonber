# 점심까지 존버

돼지런 캐릭터 때지가 점심까지, 점심이 끝나면 퇴근까지 남은 시간을 세어 주는 Windows 데스크톱 위젯입니다.

- 남은 시간을 큰 숫자와 줄어드는 동그라미로 보여 줍니다.
- 시간대마다 때지가 양손에 든 음식이 바뀝니다(빵, 한식, 양식, 고기).
- 다른 창 위에 항상 떠 있고, 점심 10분 전·점심 시작·퇴근 시각에 Windows 알림을 보냅니다.
- 출근·점심·퇴근 시각은 위젯의 톱니바퀴에서 바꿉니다.

## 받기

**[LunchJonber.exe 내려받기](https://github.com/vnfans0624/lunch-jonber/releases/latest/download/LunchJonber.exe)** (Windows 10/11, 약 12MB)

1. 내려받은 `LunchJonber.exe`를 더블클릭합니다. 설치 과정은 없습니다.
2. "Windows의 PC 보호" 창이 뜨면 **추가 정보 → 실행**을 누릅니다. 코드 서명을 하지 않은 프로그램이라 처음 한 번 뜰 수 있습니다.
3. Windows 11의 **스마트 앱 컨트롤**이 켜진 PC에서는 서명 없는 프로그램이 실행되지 않을 수 있습니다.

지우려면 exe 파일을 삭제하면 됩니다. 설정은 `%APPDATA%\LunchJonber` 폴더에 남으니 함께 지워도 됩니다.

## 직접 실행 (Python)

```
pip install pywebview
python app.py
```

## 만든 것

- 화면: `index.html` 한 파일(그림과 글꼴 포함), 창: `app.py`(pywebview)
- 글꼴: 국민연금체(© 국민연금공단)
- 캐릭터·로고: 돼지런 팀
