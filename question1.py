## 문제 1: 클래스 합성으로 복잡도 해결하기 ⭐

### 📖 배경 지식
#딕셔너리와 리스트를 여러 단계로 중첩하면 코드가 읽기 어렵고 유지보수가 힘들어집니다. 클래스로 분리하면 각 계층의 책임이 명확해지고, 코드의 가독성과 확장성이 향상됩니다.

### 🎯 문제 상황
#아래는 학생들의 과목별 성적을 관리하는 코드입니다. 딕셔너리를 중첩해서 사용하고 있어 읽기 어렵습니다.

### 💭 생각해볼 점
#- 딕셔너리 중첩 vs 클래스 분리: 어떤 방식이 더 명확한가?
#- 새로운 기능(예: 최고점, 최저점 찾기)을 추가한다면 어느 쪽이 더 쉬울까?


# 개선 전 코드 - 복잡하고 읽기 어려움
grades = {
    '김철수': {
        '수학': [90, 85, 88],
        '영어': [95, 100, 92]
    },
    '이영희': {
        '수학': [88, 92, 85],
        '영어': [90, 88, 95]
    }
}

# 김철수의 전체 평균을 구하려면?
student_name = '김철수'
total = 0
count = 0
for subject, scores in grades[student_name].items():
    total += sum(scores)
    count += len(scores)
average = total / count
print(f"{student_name}의 전체 평균: {average}")


# 개선 후

class Subject:
    def __init__(self, name):
        self.name = name
        self.scores = []
        
    def add_score(self, score):
        self.scores.append(score)
    
    def get_average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)
    
    def get_top_score(self):
        if not self.scores:
            return 0
        return max(self.scores)
    
class Student:
    def __init__(self, name):
        self.name = name
        self.subjects =[]
        
    def add_subject(self, subject):
        self.subjects.append(subject)
        
    def __str__(self):
        return f"Student(name={self.name}, subjects={[(subject.name, subject.scores) for subject in self.subjects]})"
        
    def get_average(self):
        if not self.subjects:
            return 0
        total = sum(subject.get_average() for subject in self.subjects)
        return total / len(self.subjects)
    
    def get_top_score(self):
        if not self.subjects:
            return 0
        top = max(subject.get_top_score() for subject in self.subjects)
        return top
    
    
chulsoo = Student("김철수")

# 수학 과목 생성 및 점수 추가
math = Subject("수학")
math.add_score(90)
math.add_score(85)
math.add_score(88)

# 영어 과목 생성 및 점수 추가
english = Subject("영어")
english.add_score(95)
english.add_score(40)
english.add_score(92)

# 학생에게 과목 추가
#chulsoo.add_subject(('과학',[16,64,93]))
chulsoo.add_subject(math)
chulsoo.add_subject(english)

print(f"{chulsoo.name}의 수학 평균: {math.get_average():.2f}")
print(f"{chulsoo.name}의 영어 평균: {english.get_average():.2f}")
print(f"chulsoo= {chulsoo}")
print(f"{chulsoo.name}의 전체 평균: {chulsoo.get_average():.2f}")
print()

print(f"{chulsoo.name}의 영어 최고점: {math.get_top_score():.2f}")
print(f"{chulsoo.name}의 수학 최고점: {english.get_top_score():.2f}")
print(f"{chulsoo.name}의 최고점: {chulsoo.get_top_score():.2f}")