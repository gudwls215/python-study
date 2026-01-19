## 보너스 문제: 종합 - 전자상거래 장바구니 시스템 ⭐⭐⭐

# ### 📖 배경 지식
# 실제 프로젝트에서는 여러 개념을 함께 사용합니다. 클래스 합성, 믹스인, `@classmethod`, `__call__` 등을 종합적으로 활용해봅시다.

# ### 🎯 문제 상황
# 간단한 장바구니 시스템을 만들어야 합니다. 현재는 딕셔너리로 관리하고 있어 복잡합니다.


# 개선 전 코드 - 딕셔너리 기반
cart = {
    'items': [
        {'name': '노트북', 'price': 1500000, 'quantity': 1},
        {'name': '마우스', 'price': 30000, 'quantity': 2}
    ],
    'discount_rate': 0.1  # 10% 할인
}

# 총액 계산
total = 0
for item in cart['items']:
    total += item['price'] * item['quantity']
total = total * (1 - cart['discount_rate'])
print(f"총액: {total}원")

# 새 상품 추가
cart['items'].append({'name': '키보드', 'price': 80000, 'quantity': 1})


#---------
import json

class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def get_subtotal(self):
        return self.price * self.quantity
        
    @classmethod
    def from_dict(cls, data):
        return cls(data['name'], data['price'], data.get('quantity', 1))
        
        
class DiscountMixin:
    def apply_discount(self, rate):
        if hasattr(self, 'items'):
            for item in self.items:
                item.price = int(item.price * (1 - rate))
        
class JsonSerializableMixin:
    def to_json(self):
        data = {
            'items': [item.to_dict() for item in self.items]
        }
        return json.dumps(data, ensure_ascii=False, indent=2)
    
    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        
        #

class Cart:
    def __init__(self, items, discount_rate):
        self.items = items
        self.discount_rate = discount_rate
        
    def add_item(self, item):
        self.items.append(item)

### ✅ 요구사항

# 1. **Item 클래스**
#    - 상품명, 가격, 수량 저장
#    - `get_subtotal()`: 소계 계산 메서드
#    - `@classmethod from_dict(data)`: 딕셔너리에서 생성

# 2. **DiscountMixin 클래스**
#    - `apply_discount(rate)`: 할인율 적용 메서드
#    - 장바구니의 모든 상품에 할인 적용

# 3. **JsonSerializableMixin 클래스**
#    - `to_json()`: 장바구니를 JSON으로 저장
#    - `@classmethod from_json(json_str)`: JSON에서 장바구니 복원

# 4. **ShoppingCart 클래스**
#    - 위 두 믹스인을 모두 상속
#    - `add_item(item)`: 상품 추가
#    - `remove_item(item_name)`: 상품 제거
#    - `get_total()`: 총액 계산
#    - `clear()`: 장바구니 비우기
#    - `@classmethod create_empty()`: 빈 장바구니 생성

# 5. **사용 시나리오**
#    - 빈 장바구니 생성
#    - 여러 상품 추가
#    - 10% 할인 적용
#    - 총액 출력
#    - JSON으로 저장 후 다시 불러오기

# ### 💭 생각해볼 점
# - 각 클래스의 책임이 명확한가?
# - 믹스인을 사용한 장점은?
# - 실제 서비스라면 어떤 기능을 더 추가해야 할까?