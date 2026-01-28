# Bag Replay Tool ROS2 - 분석 보고서

## 📋 개요

**bag_replay_tool_ros2**는 ROS2 bag 파일을 재생하기 위한 GUI 도구입니다. ROS1에서 ROS2로 변환된 프로젝트로, PyQt5를 사용하여 사용자 친화적인 인터페이스를 제공합니다.

---

## 🏗️ 프로젝트 구조

```
bag_replay_tool_ros2/
├── bag_replay_tool_ros2/
│   ├── __init__.py
│   └── bag_replay_tool_node.py          # 메인 애플리케이션 코드
├── launch/
│   └── bag_replay_tool.launch.py        # ROS2 launch 파일
├── ui/
│   └── bag_replay_tool.ui               # PyQt5 UI 정의 파일
├── docs/
│   └── ANALYSIS.md                      # 이 파일
├── package.xml                          # ROS2 패키지 메타데이터
├── setup.py                             # Python 패키지 설정
├── setup.cfg                            # 추가 설정
└── README.md                            # 사용 설명서
```

---

## 📦 의존성

### 필수 의존성 (package.xml)
- **rclpy**: ROS2 Python 클라이언트 라이브러리
- **rosbag2_py**: ROS2 bag 파일 API
- **sensor_msgs**: ROS2 표준 센서 메시지
- **std_msgs**: ROS2 표준 메시지

### Python 라이브러리
- **PyQt5**: GUI 프레임워크
- **yaml**: YAML 파일 파싱 (bag 메타데이터 읽기)
- **json**: JSON 파일 처리 (최근 파일 저장)
- **sqlite3**: 데이터베이스 쿼리
- **subprocess**: ros2 bag 명령 실행
- **threading**: 비동기 재생 처리

---

## 🎯 주요 기능

### 1. 파일 선택 및 관리
- **파일 브라우징**: QFileDialog를 통한 ROS2 bag 디렉토리 선택
- **유효성 검사**: `metadata.yaml` 파일 존재 확인
- **최근 파일 메뉴**: 최대 10개의 최근 사용 파일 저장
  - `~/.ros2/bag_replay_tool_recent.json`에 저장
  - 파일이 삭제되면 자동으로 목록에서 제거

### 2. Bag 정보 표시
- **메타데이터 파싱**: `metadata.yaml`에서 토픽 정보 추출
- **토픽 리스트**: 각 토픽의 타입과 메시지 개수 표시
  ```
  토픽명 (타입) - 메시지 개수
  예: /camera/image (sensor_msgs/Image) - 1500 msgs
  ```
- **Bag 정보 표시**: `ros2 bag info` 명령으로 상세 정보 출력

### 3. 토픽 선택
- **체크박스 방식**: 각 토픽을 개별 선택/선택 해제
- **기본값**: 모든 토픽이 기본으로 선택됨
- **동적 업데이트**: bag 파일 변경 시 자동 갱신

### 4. 재생 제어
- **재생(Play)**: 선택된 토픽만 재생
- **일시정지(Pause)**: SIGSTOP/SIGCONT 신호로 프로세스 제어
- **중지(Stop)**: 재생 프로세스 종료

### 5. 재생 옵션
| 옵션 | 설명 | 기본값 |
|------|------|--------|
| **Loop** | 반복 재생 | ✓ Checked |
| **Rate** | 재생 속도 (0.1x ~ 10x) | 1.0 |
| **Clock** | /clock 토픽 발행 | ✗ Unchecked |

---

## 🔧 핵심 클래스 및 메서드

### BagReplayTool 클래스

#### 초기화 및 설정
```python
__init__(self, node)
```
- UI 파일 로드 (package share 또는 상대 경로)
- 신호 연결 및 메뉴 설정
- 기본값 설정

#### 파일 관리
| 메서드 | 설명 |
|--------|------|
| `load_recent_files()` | 최근 파일 목록 로드 |
| `save_recent_files()` | 최근 파일 목록 저장 |
| `add_recent_file(file_path)` | 최근 파일 추가 |
| `update_recent_files_menu()` | 메뉴 업데이트 |
| `clear_recent_files()` | 최근 파일 삭제 |

#### 파일 선택 및 정보 표시
| 메서드 | 설명 |
|--------|------|
| `on_browse_clicked()` | 파일 선택 대화창 처리 |
| `open_recent_file(file_path)` | 최근 파일 열기 |
| `load_bag_topics(bag_file)` | metadata.yaml에서 토픽 추출 |
| `display_bag_info(bag_file)` | `ros2 bag info` 명령 실행 |

#### 토픽 관리
| 메서드 | 설명 |
|--------|------|
| `get_selected_topics()` | 선택된 토픽 목록 반환 |
| `connect_signals()` | UI 신호 연결 |

#### 재생 제어
| 메서드 | 설명 |
|--------|------|
| `on_play_clicked()` | Play 버튼 처리 |
| `on_pause_clicked()` | Pause 버튼 처리 |
| `on_stop_clicked()` | Stop 버튼 처리 |
| `stop_playback()` | 재생 중지 |
| `_playback_thread_worker()` | 재생 스레드 워커 |

---

## 🔄 재생 흐름

### 1. 초기화 단계
```
1. Bag 파일 선택 (Browse 또는 Recent)
2. metadata.yaml 유효성 검사
3. 토픽 정보 추출 및 UI 업데이트
```

### 2. 설정 단계
```
1. 재생할 토픽 선택 (체크박스)
2. 재생 옵션 설정 (Loop, Rate, Clock)
```

### 3. 재생 단계
```
1. Play 클릭
   ↓
2. ros2 bag play 명령 구성
   ↓
3. 별도 스레드에서 subprocess 실행
   ↓
4. 프로세스 모니터링
   - SIGSTOP/SIGCONT로 Pause/Resume 제어
   - stop_playback_flag로 중지 신호 수신
   ↓
5. 재생 완료 또는 중지
```

### ros2 bag play 명령 구성

```bash
ros2 bag play <bag_file> \
    [--loop] \
    --rate <rate> \
    [--clock] \
    [--topics <topic1> <topic2> ...]
```

**예시:**
```bash
ros2 bag play /path/to/bag \
    --loop \
    --rate 1.0 \
    --clock \
    --topics /camera/image /imu/data
```

---

## 🧵 멀티스레딩 아키텍처

### 스레드 구조

```
메인 스레드
├─ PyQt5 Event Loop
│  ├─ UI 이벤트 처리
│  ├─ ROS2 spin 타이머 (100ms)
│  └─ 사용자 입력 처리
│
└─ 재생 스레드 (_playback_thread_worker)
   ├─ subprocess 실행
   ├─ Pause/Resume 신호 처리
   └─ 프로세스 모니터링
```

### 스레드 안전 메커니즘
- **threading.Event()**: 스레드 간 신호 전달
  - `stop_playback_flag`: 중지 신호
  - `pause_playback_flag`: 일시정지 신호

---

## 💾 데이터 구조

### 인스턴스 변수

```python
# 파일 관리
self.current_bag_file = None
self.bag_topics = {}  # {topic_name: topic_type}
self.recent_files = []  # 최근 파일 경로 목록

# 재생 제어
self.playback_thread = None
self.stop_playback_flag = threading.Event()
self.pause_playback_flag = threading.Event()
self.is_paused = False

# 설정
self.max_recent_files = 10
self.recent_files_config_path = ~/.ros2/bag_replay_tool_recent.json
```

---

## 📝 메타데이터 파싱 예시

### metadata.yaml 구조

```yaml
rosbag2_bagfile_information:
  topics_with_message_count:
    - topic_metadata:
        name: /camera/image
        type: sensor_msgs/Image
      message_count: 1500
    - topic_metadata:
        name: /imu/data
        type: sensor_msgs/Imu
      message_count: 3000
```

### 파싱 결과

```python
self.bag_topics = {
    '/camera/image': 'sensor_msgs/Image',
    '/imu/data': 'sensor_msgs/Imu'
}
```

---

## ⚠️ 에러 처리

### 주요 에러 처리 시나리오

| 상황 | 처리 방식 |
|------|---------|
| UI 파일 미발견 | 패키지 share 및 상대 경로 모두 검색 후 실패 시 종료 |
| 잘못된 Bag 파일 | metadata.yaml 미존재 시 경고 메시지 표시 |
| 최근 파일 삭제 | 목록에서 자동 제거 |
| 재생 명령 실패 | stderr 로깅 및 사용자 알림 |
| 스레드 타임아웃 | 강제 종료 (SIGKILL) |

---

## 🎨 UI 구성 요소 (bag_replay_tool.ui)

### 주요 위젯

```
메인 윈도우
├─ 메뉴바
│  └─ File
│     ├─ Open Bag File (Ctrl+O)
│     ├─ Recent Files (동적 생성)
│     └─ Clear Recent Files
│
├─ 파일 선택 영역
│  ├─ line_edit_file_path: 파일 경로 표시
│  └─ btn_browse: 파일 브라우즈 버튼
│
├─ 정보 표시 영역
│  └─ text_bag_info: Bag 정보 표시
│
├─ 토픽 선택 영역
│  └─ list_topics: 토픽 체크박스 리스트
│
├─ 재생 제어 영역
│  ├─ btn_play: 재생
│  ├─ btn_pause: 일시정지
│  └─ btn_stop: 중지
│
├─ 재생 옵션 영역
│  ├─ checkbox_loop: 반복 재생
│  ├─ spinbox_rate: 재생 속도
│  └─ checkbox_clock: 시뮬레이션 시간 발행
│
└─ 상태 표시
   └─ label_status: 현재 상태 표시
```

---

## 🚀 실행 방식

### 1. Launch 파일을 통한 실행
```bash
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py
```

### 2. 직접 실행
```bash
ros2 run bag_replay_tool_ros2 bag_replay_tool_node
```

### 3. Python에서 직접 실행
```bash
python3 -m bag_replay_tool_ros2.bag_replay_tool_node
```

---

## 📊 버전 정보

- **패키지 버전**: 2.0.0
- **라이선스**: MIT
- **원본**: ROS1에서 ROS2로 변환

---

## 🔍 주요 특징

### ✅ 장점
1. **사용자 친화적 GUI**: PyQt5 기반의 직관적인 인터페이스
2. **효율적인 토픽 선택**: 필요한 토픽만 재생 가능
3. **재생 제어**: Play/Pause/Stop 기능
4. **속도 조절**: 0.1x ~ 10x 범위의 재생 속도 조절
5. **최근 파일 관리**: 자동 저장 및 복구
6. **멀티스레딩**: UI 응답성 유지
7. **로깅**: 상세한 로깅으로 디버깅 용이

### ⚠️ 주의사항
1. **프로세스 기반**: ros2 bag 명령을 subprocess로 실행
2. **일시정지 구현**: SIGSTOP/SIGCONT 신호 사용 (platform-specific)
3. **Pause 기능 제한**: Linux/Unix에서만 완전 지원 (Windows 미지원)

---

## 🔗 통합 포인트

### ROS2 Integration
- rclpy를 사용한 ROS2 노드 생성
- 100ms 타이머로 ROS2 spin 처리
- 상용 노드로 등록 가능

### 외부 명령 호출
```
ros2 bag play  → 메인 재생 명령
ros2 bag info  → Bag 정보 표시
```

---

## 📈 실행 환경

### 시스템 요구사항
- **OS**: Linux/Unix (Windows에서는 Pause/Resume 미지원)
- **ROS2**: Humble 이상 권장
- **Python**: 3.6 이상
- **PyQt5**: 5.12 이상

### 의존성 설치
```bash
sudo apt-get install python3-pyqt5
colcon build --packages-select bag_replay_tool_ros2
source install/setup.bash
```

---

## 📝 설정 파일 위치

| 파일 | 경로 |
|------|------|
| 최근 파일 목록 | `~/.ros2/bag_replay_tool_recent.json` |
| 설치 위치 | `install/bag_replay_tool_ros2/` |
| Launch 파일 | `install/bag_replay_tool_ros2/share/bag_replay_tool_ros2/launch/` |
| UI 파일 | `install/bag_replay_tool_ros2/share/bag_replay_tool_ros2/ui/` |

---

## 🎓 사용 흐름도

```
시작
 │
 ├─→ Bag 파일 선택 (Browse 또는 Recent)
 │    ↓
 ├─→ 메타데이터 파싱 및 토픽 표시
 │    ↓
 ├─→ 재생할 토픽 선택 (체크박스)
 │    ↓
 ├─→ 재생 옵션 설정
 │    ↓
 ├─→ Play 클릭
 │    ├─→ Pause 클릭 → 일시정지
 │    │    ├─→ Play 클릭 → 재개
 │    │    └─→ Stop 클릭 → 중지
 │    │
 │    ├─→ Stop 클릭 → 중지
 │    │
 │    └─→ 자동 완료
 │
 └─→ 종료 (또는 다시 다른 Bag 파일 선택)
```

---

## 🔧 커스터마이제이션 가능 영역

1. **UI 수정**: `ui/bag_replay_tool.ui` (Qt Designer로 편집 가능)
2. **기본 설정**: `bag_replay_tool_node.py`의 `set_default_values()` 메서드
3. **최대 최근 파일 개수**: `self.max_recent_files = 10`
4. **ROS2 spin 주기**: `timer.start(100)` (밀리초)

---

## 📚 참고 자료

- [ROS2 Bag Documentation](https://docs.ros.org/en/humble/Concepts/Beginner-Client-Libraries/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html)
- [PyQt5 Documentation](https://www.riverbankcomputing.com/software/pyqt/)
- [rclpy API](https://docs.ros.org/en/humble/p/rclpy/)

---

**작성일**: 2026-01-28
**분석 대상**: bag_replay_tool_ros2 v2.0.0
