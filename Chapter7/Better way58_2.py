from queue import Queue
from threading import Thread
from threading import Lock
import time

from queue import Queue

# 동시성 제어: 스레드 종료를 안전하게 관리하는 큐
class ClosableQueue(Queue):
    SENTINEL = object()  # 큐 종료 신호로 사용할 특수 객체

    def close(self):
        # 큐에 종료 신호(SENTINEL)를 추가하여 스레드에 종료를 알림
        self.put(self.SENTINEL)

    def __iter__(self):
        # 큐를 반복 가능한 객체로 만들어 for 루프에서 사용 가능하게 함
        while True:
            item = self.get()  # 큐에서 항목을 가져옴 (비어있으면 대기)
            try:
                if item is self.SENTINEL:
                    # 종료 신호를 받으면 반복을 종료하여 스레드 종료
                    return
                # 종료 신호가 아니면 항목을 반환
                yield item
            finally:
                # 항목 처리 완료를 큐에 알림 (task_done은 join을 해제하는 신호)
                self.task_done()

# 동시성 제어: 스레드들 간의 작업 전달을 위한 공유 자료구조
in_queue = ClosableQueue()  # 작업을 입력받는 큐
out_queue = ClosableQueue()  # 처리 결과를 출력하는 큐

# 동시성 제어: 독립적으로 작업을 처리하는 워커 스레드
class StoppableWorker(Thread):
    def __init__(self, func, in_queue, out_queue, **kwargs):
        super().__init__(**kwargs)  # 부모 Thread 클래스 초기화
        self.func = func  # 처리할 작업 함수
        self.in_queue = in_queue  # 입력 큐 (작업 가져오기)
        self.out_queue = out_queue  # 출력 큐 (결과 저장)

    def run(self):
        # 입력 큐가 종료될 때까지 반복적으로 작업 처리
        for item in self.in_queue:  # 큐에서 항목을 하나씩 가져옴
            result = self.func(item)  # 작업 함수로 처리
            self.out_queue.put(result)  # 결과를 출력 큐에 저장

# 생명 게임의 셀 상태 표현
ALIVE = '*'  # 살아있는 셀
EMPTY = '-'  # 죽은 셀

class SimulationError(Exception):
    pass

# 생명 게임의 격자 (게임판)
class Grid:
    def __init__(self, height, width):
        self.height = height  # 격자의 높이
        self.width = width  # 격자의 너비
        self.rows = []  # 격자의 행
        # 모든 셀을 EMPTY(-)로 초기화
        for _ in range(self.height):
            self.rows.append([EMPTY] * self.width)

    def get(self, y, x):
        # 좌표 (y, x)의 셀 상태를 반환 (토러스 구조: 경계를 넘으면 반대쪽에서 나옴)
        return self.rows[y % self.height][x % self.width]

    def set(self, y, x, state):
        # 좌표 (y, x)의 셀 상태를 변경 (토러스 구조)
        self.rows[y % self.height][x % self.width] = state

    def __str__(self):
        # 격자를 문자열로 표현 (출력용)
        output = ''
        for row in self.rows:
            for cell in row:
                output += cell  # 각 셀을 연결
            output += '\n'  # 각 행마다 줄바꿈
        return output

# 특정 셀의 주변 8개 셀 중 살아있는 셀의 개수를 센다
def count_neighbors(y, x, get):
    # 주변 8방향의 셀 상태를 가져옴
    n_ = get(y - 1, x + 0) # 북(N)
    ne = get(y - 1, x + 1) # 북동(NE)
    e_ = get(y + 0, x + 1) # 동(E)
    se = get(y + 1, x + 1) # 남동(SE)
    s_ = get(y + 1, x + 0) # 남(S)
    sw = get(y + 1, x - 1) # 남서(SW)
    w_ = get(y + 0, x - 1) # 서(W)
    nw = get(y - 1, x - 1) # 북서(NW)
    neighbor_states = [n_, ne, e_, se, s_, sw, w_, nw]  # 주변 셀들의 상태 모음
    count = 0  # 살아있는 이웃의 개수
    for state in neighbor_states:
        if state == ALIVE:  # 살아있는 셀이면 카운트 증가
            count += 1
    return count

# 생명 게임의 규칙: 현재 상태와 이웃 개수로 다음 상태를 결정
def game_logic(state, neighbors):
    if state == ALIVE:  # 현재 셀이 살아있으면
        if neighbors < 2:
            return EMPTY # 규칙 1: 이웃이 2개 미만이면 외로움으로 죽음
        elif neighbors > 3:
            return EMPTY # 규칙 2: 이웃이 3개 초과이면 과밀로 죽음
    else:  # 현재 셀이 죽어있으면
        if neighbors == 3:
            return ALIVE # 규칙 3: 정확히 3개의 살아있는 이웃이 있으면 번식으로 생성
    # 여기서 블러킹 I/O를 수행할 수 있음 (예: 소켓 통신)
    #data = my_socket.recv(100)
    return state  # 규칙을 만족하지 않으면 상태 유지

# 스레드에서 실행할 작업: 특정 셀의 다음 상태를 계산
def game_logic_thread(item):
    y, x, state, neighbors = item  # 입력에서 좌표, 현재 상태, 이웃 개수 추출
    try:
        # 게임 규칙에 따라 다음 상태 계산
        next_state = game_logic(state, neighbors)
    except Exception as e:
        # 예외 발생 시 예외 객체를 상태로 저장 (에러 처리)
        next_state = e
    return (y, x, next_state)  # 좌표와 다음 상태를 반환

# 동시성 제어: 워커 스레드 5개 생성 및 실행
threads = []  # 워커 스레드들을 저장하는 리스트
for _ in range(5):  # 5개의 워커 스레드 생성
    # 각 워커 스레드는 game_logic_thread 함수를 실행
    thread = StoppableWorker(
        game_logic_thread,  # 실행할 작업 함수
        in_queue,  # 작업을 가져올 입력 큐
        out_queue  # 결과를 저장할 출력 큐
    )
    thread.start()  # 스레드 시작 (즉시 실행 대기)
    threads.append(thread)  # 나중에 종료할 수 있도록 리스트에 저장

def step_cell(y, x, get, set):
    state = get(y, x)
    neighbors = count_neighbors(y, x, get)
    next_state = game_logic(state, neighbors)
    set(y, x, next_state)

class ColumnPrinter:
    def __init__(self):
        self.columns = []

    def append(self, data):
        self.columns.append(data)

    def __str__(self):
        row_count = 1
        for data in self.columns:
            row_count = max(
                row_count, len(data.splitlines()) + 1)

        rows = [''] * row_count
        for j in range(row_count):
            for i, data in enumerate(self.columns):
                line = data.splitlines()[max(0, j - 1)]
                if j == 0:
                    padding = ' ' * (len(line) // 2)
                    rows[j] += padding + str(i) + padding
                else:
                    rows[j] += line

                if (i + 1) < len(self.columns):
                    rows[j] += ' | '

        return '\n'.join(rows)

# 파이프라인 시뮬레이션: 팬아웃(분산)과 팬인(수집)을 통한 병렬 처리
def simulate_pipeline(grid, in_queue, out_queue):
    # === 팬아웃(Fan-Out) 단계: 작업 분산 ===
    # 모든 셀에 대한 작업을 워커 스레드들에게 분배
    for y in range(grid.height):
        for x in range(grid.width):
            state = grid.get(y, x)  # 현재 셀의 상태
            neighbors = count_neighbors(y, x, grid.get)  # 이웃 개수 계산
            # 작업을 입력 큐에 추가 (여러 워커 스레드가 병렬로 처리)
            in_queue.put((y, x, state, neighbors))  # 팬아웃
    
    # in_queue.join(): 모든 워커 스레드가 작업을 완료할 때까지 대기
    # (task_done()이 각 작업마다 호출될 때까지 블로킹)
    in_queue.join()
    
    # 모든 작업이 완료되었으므로 출력 큐 종료 신호 전송
    out_queue.close()
    
    # === 팬인(Fan-In) 단계: 결과 수집 ===
    # 워커 스레드들이 처리한 결과를 수집하여 새로운 격자 생성
    next_grid = Grid(grid.height, grid.width)
    for item in out_queue:  # 출력 큐에서 처리된 결과를 하나씩 가져옴
        y, x, next_state = item  # 좌표와 다음 상태 추출
        if isinstance(next_state, Exception):  # 예외 처리
            raise SimulationError(y, x) from next_state
        # 새로운 격자에 다음 상태 설정
        next_grid.set(y, x, next_state)

    return next_grid  # 업데이트된 격자 반환

# 생명 게임 초기화: 5x9 격자 생성
grid = Grid(5, 9)
# 초기 살아있는 셀 배치
grid.set(0, 3, ALIVE)
grid.set(1, 4, ALIVE)
grid.set(2, 2, ALIVE)
grid.set(2, 3, ALIVE)
grid.set(2, 4, ALIVE)

# 각 단계의 격자를 저장하여 출력
columns = ColumnPrinter()
for i in range(5):  # 5 단계 시뮬레이션
    columns.append(str(grid))  # 현재 격자 상태 저장
    # 워커 스레드들이 병렬로 다음 상태를 계산
    grid = simulate_pipeline(grid, in_queue, out_queue)

# 모든 단계의 격자를 나란히 출력
print(columns)

# === 동시성 제어: 워커 스레드 종료 ===
# 모든 스레드에 종료 신호 전송
for thread in threads:
    in_queue.close()  # 각 스레드의 입력 큐 종료 (SENTINEL 추가)
for thread in threads:
    thread.join()  # 모든 스레드가 종료될 때까지 대기
