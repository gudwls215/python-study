## 문제 5: `collections.abc`로 표준 인터페이스 구현하기 ⭐⭐⭐

# ### 📖 배경 지식
# 커스텀 컨테이너를 만들 때 `collections.abc`의 추상 클래스를 상속하면, 표준 인터페이스를 강제하고 일부 메서드를 자동으로 제공받을 수 있습니다.

# ### 🎯 문제 상황
# 범위로 접근 가능한 커스텀 리스트를 만들었지만, 표준 리스트 메서드들이 작동하지 않습니다.


# 개선 전 코드 - 불완전한 커스텀 컨테이너
# class RangeList:
#     """시작과 끝 값을 받아 범위를 표현하는 리스트"""
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end
    
#     def __getitem__(self, index):
#         if index < 0 or index >= len(self):
#             raise IndexError("Index out of range")
#         return self.start + index
    
#     def __len__(self):
#         return self.end - self.start

# # 사용
# r = RangeList(10, 15)  # [10, 11, 12, 13, 14]
# print(r[0])      # 10 - 작동함
# print(len(r))    # 5 - 작동함
# print(r.index(12))  # AttributeError! - index 메서드가 없음
# print(r.count(10))  # AttributeError! - count 메서드가 없음
# print(13 in r)      # TypeError! - __contains__가 없음


# 위 코드의 문제점:
# - `index()`, `count()`, `__contains__` 등을 직접 구현해야 함
# - 표준 시퀀스처럼 동작하지 않음
# - 어떤 메서드를 구현해야 하는지 명확하지 않음

# ### ✅ 요구사항
# `collections.abc.Sequence`를 상속하여 RangeList를 개선하세요.

# 1. **RangeList 클래스** 개선
#    - `collections.abc.Sequence`를 상속
#    - 필수 메서드: `__getitem__`, `__len__` 구현
#    - 보너스로 `index()`, `count()`, `__contains__` 자동 제공됨

# 2. **테스트**
#    - 인덱스 접근 (`r[2]`)
#    - 길이 확인 (`len(r)`)
#    - 값 찾기 (`r.index(12)`)
#    - 개수 세기 (`r.count(10)`)
#    - 멤버십 테스트 (`13 in r`)
#    - 슬라이싱 (`r[1:3]`)

# ### 💭 생각해볼 점
# # - Sequence 상속으로 공짜로 얻은 메서드는?

# Sequence를 상속하면 index(), count(), __contains__ 등 여러 표준 메서드를 자동으로 사용할 수 있습니다.

# # - 만약 필수 메서드를 구현하지 않으면 어떻게 될까?

# 필수 메서드(__getitem__, __len__)를 구현하지 않으면 TypeError가 발생하며, 인스턴스 생성이나 메서드 호출이 불가능합니다.

# # - 다른 추상 클래스는? (`MutableSequence`, `Mapping`, `Set` 등)

# 다른 추상 클래스에는 MutableSequence(수정 가능한 시퀀스), Mapping(딕셔너리 인터페이스), Set(집합 인터페이스) 등이 있습니다. 각각의 필수 메서드를 구현하면 해당 표준 컨테이너처럼 동작할 수 있습니다.

from collections.abc import Sequence 


class RangeList(Sequence):
    """시작과 끝 값을 받아 범위를 표현하는 리스트"""
    def __init__(self, start, end):
        self.start = start
        self.end = end
    
    def __getitem__(self, index):
        if index < 0 or index >= len(self):
            raise IndexError("Index out of range")
        return self.start + index
    
    def __len__(self):
        return self.end - self.start
    
# 사용
r = RangeList(10, 15)  # [10, 11, 12, 13, 14]
print(r[0])      # 10 - 작동함
print(len(r))    # 5 - 작동함
print(r.index(12))  # AttributeError! - index 메서드가 없음
print(r.count(10))  # AttributeError! - count 메서드가 없음
print(13 in r)      # TypeError! - __contains__가 없음