## 문제 2: `__call__` 메서드로 상태를 가진 함수 만들기 ⭐⭐

### 📖 배경 지식
# 파이썬에서 함수는 일급 객체이므로 인자로 전달할 수 있습니다. 하지만 함수는 상태를 저장하기 어렵습니다. 클로저를 사용할 수도 있지만, `__call__` 메서드를 가진 클래스를 사용하면 더 명확하고 이해하기 쉬운 코드를 작성할 수 있습니다.

### 🎯 문제 상황
# 아래는 숫자 입력을 검증하고, 실패 횟수를 추적하는 코드입니다. 클로저를 사용하고 있어 `nonlocal` 키워드가 필요하고, 코드의 의도를 파악하기 어렵습니다.

# 개선 전 코드 - 클로저 사용
def create_validator(min_val, max_val):
    fail_count = 0  # 검증 실패 횟수
    
    def validate(value):
        nonlocal fail_count  # 외부 변수 수정을 위해 필요
        if min_val <= value <= max_val:
            return True
        else:
            fail_count += 1
            return False
    
    # 실패 횟수를 확인하려면 별도 함수가 필요
    def get_fail_count():
        return fail_count
    
    return validate, get_fail_count

# 사용
validator, get_count = create_validator(0, 100)
print(validator(50))    # True
print(validator(150))   # False
print(validator(-10))   # False
print(f"실패 횟수: {get_count()}")  # 2


### ✅ 요구사항
#`__call__` 메서드를 가진 `RangeValidator` 클래스로 위 코드를 개선하세요.

# 1. **RangeValidator 클래스** 작성
#    - `__init__(min_val, max_val)`: 최소값, 최대값 저장
#    - `fail_count` 속성: 검증 실패 횟수 추적
#    - `__call__(value)`: 값이 범위 내에 있으면 True, 아니면 False 반환 (실패 시 fail_count 증가)
#    - `reset()`: 실패 횟수를 0으로 초기화하는 메서드

# 2. 개선된 코드로 검증 수행

### 💭 생각해볼 점
# # - 클로저 vs `__call__` 클래스: 어떤 방식이 더 명확한가?
# 상태(예: 실패 횟수)를 객체의 속성으로 명확하게 관리할 수 있고, 코드의 의도가 분명하게 드러납니다.
# 클로저는 nonlocal 등 문법적 요소가 필요해 가독성이 떨어질 수 있습니다.

# # - `validator.fail_count`처럼 속성에 직접 접근 가능한 장점은?

# validator.fail_count처럼 속성에 직접 접근하면,

# 객체의 상태를 쉽게 확인·수정할 수 있고, 여러 메서드에서 일관되게 사용할 수 있습니다.
# 별도의 getter 함수 없이 속성에 바로 접근할 수 있어 코드가 간결해집니다.

# # - 어떤 상황에서 `__call__`을 사용하는 것이 유용할까?

# __call__을 사용하는 것이 유용한 상황은

# 함수처럼 동작하지만 내부에 상태를 유지해야 할 때(예: 누적, 카운트, 캐시 등)
# 여러 번 호출되며, 각 호출 간에 정보를 저장하거나 추적해야 할 때
# 함수와 객체의 장점을 모두 활용하고 싶을 때입니다.


class RangeValidator:
    def __init__(self, min_val, max_val):
        self.min_val = min_val
        self.max_val = max_val
        self.fail_count = 0

    def __call__(self, value):
        if self.min_val <= value <= self.max_val:
            return True
        else:
            self.fail_count += 1
            return False
    
    def reset(self):
        self.fail_count = 0
        

rangeValidator = RangeValidator(0,100)

print(rangeValidator(150))
print(rangeValidator(150))
print(rangeValidator(-10))
print(rangeValidator(50))
print(rangeValidator.fail_count)
        
rangeValidator.reset()
print(rangeValidator.fail_count)
    
    
    