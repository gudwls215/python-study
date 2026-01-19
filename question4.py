## 문제 4: 믹스인으로 재사용 가능한 기능 분리하기 ⭐⭐⭐

# ### 📖 배경 지식
# 믹스인(Mixin)은 다른 클래스에 특정 기능을 "섞어 넣는" 작은 클래스입니다. 상속을 통해 여러 클래스에서 같은 기능을 재사용할 수 있습니다.

# ### 🎯 문제 상황
# 여러 클래스에서 JSON 직렬화 기능이 필요합니다. 각 클래스마다 중복된 코드를 작성하고 있습니다.


# 개선 전 코드 - 중복이 많음
import json

# class User:
#     def __init__(self, name, email):
#         self.name = name
#         self.email = email
    
#     def to_json(self):
#         return json.dumps({
#             'name': self.name,
#             'email': self.email
#         }, ensure_ascii=False)

# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
    
#     def to_json(self):
#         return json.dumps({
#             'name': self.name,
#             'price': self.price
#         }, ensure_ascii=False)

# class Order:
#     def __init__(self, order_id, amount):
#         self.order_id = order_id
#         self.amount = amount
    
#     def to_json(self):
#         return json.dumps({
#             'order_id': self.order_id,
#             'amount': self.amount
#         }, ensure_ascii=False)

# # 사용
# user = User("김철수", "chulsoo@example.com")
# product = Product("노트북", 1500000)
# order = Order("ORD-001", 1500000)

# print(user.to_json())
# print(product.to_json())
# print(order.to_json())

# 위 코드의 문제점:
# - `to_json` 메서드가 매번 반복됨
# - 새 클래스를 만들 때마다 같은 코드를 다시 작성
# - JSON 직렬화 방식을 변경하려면 모든 클래스를 수정해야 함

# ### ✅ 요구사항
# 믹스인을 사용해서 코드를 개선하세요.

# 1. **JsonSerializableMixin 클래스** 작성
#    - `to_json()`: 객체를 JSON 문자열로 변환
#    - `to_dict()`: 객체를 딕셔너리로 변환 (private 속성 제외)
#    - `@classmethod from_json(json_str)`: JSON 문자열에서 객체 생성

# 2. **User, Product, Order 클래스** 개선
#    - JsonSerializableMixin을 상속받아 기능 재사용
#    - 중복 코드 제거

# 3. 양방향 변환 테스트 (객체 → JSON → 객체)

# ### 💭 생각해볼 점
# # - 믹스인 사용 전후의 코드 줄 수 차이는?

# 믹스인 사용 전에는 각 클래스마다 JSON 관련 메서드를 반복해서 작성해야 하므로 코드 줄 수가 많아집니다. 믹스인을 사용하면 공통 기능을 한 번만 정의하고 여러 클래스에서 재사용할 수 있어 전체 코드가 훨씬 짧아집니다.

# # - 새로운 클래스에 JSON 기능을 추가할 때 어떤 방식이 더 쉬울까?

# 새로운 클래스에 JSON 기능을 추가할 때, 믹스인 방식을 사용하면 해당 믹스인만 상속받으면 되므로 매우 쉽고 빠르게 기능을 확장할 수 있습니다. (코드 중복 없이 기능 추가 가능)

# # - 믹스인을 너무 많이 사용하면 어떤 문제가 생길까?

# 믹스인을 너무 많이 사용하면 클래스의 상속 구조가 복잡해지고, 어떤 기능이 어디서 왔는지 파악하기 어려워집니다. 네이밍 충돌, 다중 상속에 따른 예기치 않은 동작 등 유지보수성이 떨어질 수 있습니다.



class DictMixin:
    def to_dict(self):
        return {
            key: value for key, value in self.__dict__.items() if not key.startswith('_')
        }

class JsonMixin:
    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)
    
    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(**data)
    

class User(DictMixin, JsonMixin):
    def __init__(self, name, email):
        self.name = name
        self.email = email
    

user = User("민형","test@test.com")

j1 = user.to_json()
print(j1)
d1 = user.from_json(j1)

print(d1)
d2 = user.to_dict()
print(d2)

print(User.from_json(j1).to_dict())