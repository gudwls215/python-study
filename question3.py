## 문제 3: `@classmethod`로 다양한 생성자 만들기 ⭐⭐

### 📖 배경 지식
# 파이썬에는 `__init__` 생성자만 하나 존재합니다. 다양한 형태의 데이터로부터 객체를 생성하고 싶을 때, `@classmethod`를 사용하면 여러 "대체 생성자"를 만들 수 있습니다.

### 🎯 문제 상황
# 날짜 데이터를 다양한 형태로 받아서 처리해야 하는 상황입니다.

# 개선 전 코드 - 파싱 로직이 외부에 분산됨
# class Date:
#     def __init__(self, year, month, day):
#         self.year = year
#         self.month = month
#         self.day = day
    
#     def __str__(self):
#         return f"{self.year}-{self.month:02d}-{self.day:02d}"

# # 문자열에서 생성하려면 외부에서 파싱 필요
# date_str = "2026-01-19"
# parts = date_str.split('-')
# d1 = Date(int(parts[0]), int(parts[1]), int(parts[2]))

# # 딕셔너리에서 생성하려면 또 다른 방식 필요
# date_dict = {'year': 2026, 'month': 1, 'day': 19}
# d2 = Date(date_dict['year'], date_dict['month'], date_dict['day'])

# # 오늘 날짜로 생성하려면?
# from datetime import datetime
# now = datetime.now()
# d3 = Date(now.year, now.month, now.day)

# print(d1, d2, d3)


# 위 코드의 문제점:
# - 파싱 로직이 Date 클래스 외부에 있어 재사용이 어려움
# - 같은 작업을 여러 곳에서 반복해야 함
# - Date 클래스의 책임이 불명확함

# ### ✅ 요구사항
# `@classmethod`를 사용해서 Date 클래스를 개선하세요.

# 1. **Date 클래스 개선**
#    - 기본 `__init__(year, month, day)` 유지
#    - `@classmethod from_string(date_str)`: "YYYY-MM-DD" 형식 문자열에서 생성
#    - `@classmethod from_dict(date_dict)`: 딕셔너리에서 생성
#    - `@classmethod today()`: 오늘 날짜로 생성
#    - `__str__()`: "YYYY-MM-DD" 형식으로 출력

# 2. 세 가지 방식으로 Date 객체 생성 및 출력

# ### 💭 생각해볼 점
# # - 파싱 로직을 클래스 내부로 이동시킨 장점은?

# 객체 생성 방식을 일관성 있게 관리할 수 있고, 코드 중복이 줄어듭니다.
# Date와 관련된 모든 생성 방법이 한 곳에 모여 있어 유지보수와 확장성이 좋아집니다

# # - 일반 메서드 대신 `@classmethod`를 사용하는 이유는?

# 인스턴스가 없어도 클래스를 통해 객체를 생성할 수 있기 때문입니다.
# 다양한 입력(문자열, 딕셔너리 등)으로 객체를 생성하는 "대체 생성자" 역할을 할 수 있습니다.

# # - 실제 프로젝트에서 어떤 상황에 유용할까? (예: API 응답 파싱, 파일 읽기)

# 외부 데이터(API 응답, 파일, DB 등)로부터 객체를 만들 때
# 여러 입력 포맷을 지원해야 할 때(예: 날짜, 설정값, 사용자 정보 등)
# 파싱, 변환, 검증 로직을 객체 생성과 함께 처리하고 싶을 때입니다

from datetime import datetime

class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
    
    @classmethod
    def from_string(cls, date_str):
        year, month, day = date_str.split('-')
        return cls(int(year), int(month), int(day))
    
    @classmethod
    def from_dict(cls, date_dict):
        return cls(int(date_dict['year']), int(date_dict['month']), int(date_dict['day']))
        
    @classmethod
    def today(cls):
        """오늘 날짜로 Date 객체 생성"""
        now = datetime.now()
        return cls(now.year, now.month, now.day)
        
    def __str__(self):
        return f"{self.year}-{self.month:02d}-{self.day:02d}"
    
    
d1 = Date(2026, 1, 19)                              # 기본 생성자
d2 = Date.from_string("2026-01-19")                 # 문자열에서 생성
d3 = Date.from_dict({'year': 2026, 'month': 1, 'day': 19})  # 딕셔너리에서 생성
d4 = Date.today()                                   # 오늘 날짜로 생성

print(f"기본 생성자: {d1}")
print(f"문자열에서: {d2}")
print(f"딕셔너리에서: {d3}")
print(f"오늘 날짜: {d4}")
print()