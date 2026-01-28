# Bag Replay Tool Launch 파일 가이드

## 📋 개요

Bag Replay Tool을 실행하기 위한 3가지 레벨의 launch 파일을 제공합니다:

1. **기본 버전**: `bag_replay_tool.launch.py` (권장)
2. **최소 버전**: `bag_replay_tool_simple.launch.py` (간단한 실행)
3. **고급 버전**: `bag_replay_tool_advanced.launch.py` (RViz 통합 등)

---

## 🚀 사용 방법

### 기본 실행 (권장)

```bash
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py
```

### 최소 버전 실행

```bash
ros2 launch bag_replay_tool_ros2 bag_replay_tool_simple.launch.py
```

### 직접 실행 (Launch 파일 없이)

```bash
ros2 run bag_replay_tool_ros2 bag_replay_tool_node
```

---

## 📝 Launch 파일 상세 설명

### 1. bag_replay_tool.launch.py (기본 버전)

**위치**: `launch/bag_replay_tool.launch.py`

**특징**:
- 설정 가능한 런칭 인수 제공
- 표준 ROS2 패턴 준수
- 프로덕션 환경에 적합

**사용 가능한 인수**:

| 인수 | 기본값 | 설명 |
|------|--------|------|
| `node_name` | `bag_replay_tool` | 노드 이름 |
| `namespace` | `` (없음) | 노드 네임스페이스 |
| `output` | `screen` | 로그 출력 방식 (`screen` 또는 `log`) |

**사용 예시**:

```bash
# 기본 실행
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py

# 커스텀 노드 이름
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py node_name:=my_bag_tool

# 네임스페이스 설정
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py namespace:=/robocar

# 로그 파일 저장
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py output:=log
```

**기능**:
- ✅ 로그 메시지 출력
- ✅ 런칭 인수 선언
- ✅ 색상 출력 활성화 (emulate_tty=True)
- ✅ 정보 로그 레벨 설정

---

### 2. bag_replay_tool_simple.launch.py (최소 버전)

**위치**: `launch/bag_replay_tool_simple.launch.py`

**특징**:
- 최소한의 설정
- 빠른 실행
- 추가 인수 없음

**사용 예시**:

```bash
ros2 launch bag_replay_tool_ros2 bag_replay_tool_simple.launch.py
```

**기능**:
- ✅ 단순 노드 실행
- ✅ 화면 출력
- ✅ 설정 최소화

**사용 사례**:
- 빠른 테스트
- 스크립트 자동화
- 추가 설정 필요 없는 경우

---

### 3. bag_replay_tool_advanced.launch.py (고급 버전)

**위치**: `launch/bag_replay_tool_advanced.launch.py`

**특징**:
- RViz 통합 시각화
- 클록 브릿지 지원
- 고급 시뮬레이션 기능

**사용 가능한 인수**:

| 인수 | 기본값 | 설명 |
|------|--------|------|
| `node_name` | `bag_replay_tool` | 노드 이름 |
| `namespace` | `` (없음) | 노드 네임스페이스 |
| `output` | `screen` | 로그 출력 방식 |
| `use_rviz` | `false` | RViz 실행 여부 |
| `rviz_config` | `default.rviz` | RViz 설정 파일 |
| `use_clock_bridge` | `false` | 클록 브릿지 활성화 |

**사용 예시**:

```bash
# RViz와 함께 실행
ros2 launch bag_replay_tool_ros2 bag_replay_tool_advanced.launch.py use_rviz:=true

# 클록 브릿지와 함께 실행
ros2 launch bag_replay_tool_ros2 bag_replay_tool_advanced.launch.py use_clock_bridge:=true

# 모든 기능 활성화
ros2 launch bag_replay_tool_ros2 bag_replay_tool_advanced.launch.py \
    use_rviz:=true \
    use_clock_bridge:=true \
    namespace:=/robocar
```

**기능**:
- ✅ 선택적 RViz 실행
- ✅ 클록 브릿지 지원
- ✅ 패키지 공유 디렉토리 활용
- ✅ 조건부 노드 실행

**주의사항**:
- ⚠️ RViz 설정 파일이 필요 (아직 생성되지 않음)
- ⚠️ `topic_tools` 패키지 필요 (`ros2 bag play`에서 `/clock` 토픽 제공)

---

## 🔧 Launch 파일 구조

### 기본 구성요소

```python
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

# 1. 런칭 인수 선언
DeclareLaunchArgument(name, default_value, description)

# 2. 노드 정의
Node(
    package='package_name',
    executable='executable_name',
    name='node_name',
    namespace='namespace',
    output='screen',
    parameters=[],
)

# 3. LaunchDescription 반환
LaunchDescription([
    # 선언된 인수와 노드들
])
```

---

## 📊 선택 가이드

### 어떤 Launch 파일을 사용할까?

```
상황 분석
    ↓
의존성 필요? 추가 기능?
    ├─ NO → bag_replay_tool_simple.launch.py 사용
    │
    └─ YES
        ├─ RViz 시각화?
        │   └─ YES → bag_replay_tool_advanced.launch.py (use_rviz:=true)
        │
        ├─ 클록 동기화?
        │   └─ YES → bag_replay_tool_advanced.launch.py (use_clock_bridge:=true)
        │
        └─ 기본 실행?
            └─ bag_replay_tool.launch.py 사용
```

---

## 🚨 트러블슈팅

### Launch 파일을 찾을 수 없음

```bash
$ ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py
[ERROR] package 'bag_replay_tool_ros2' not found
```

**해결방법**:

```bash
# 1. 패키지 빌드
cd ~/ros2_ws
colcon build --packages-select bag_replay_tool_ros2

# 2. 환경 설정
source install/setup.bash

# 3. 다시 실행
ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py
```

### 인수가 작동하지 않음

```bash
$ ros2 launch bag_replay_tool_ros2 bag_replay_tool.launch.py \
    node_name:=my_tool
[ERROR] Could not find launch argument 'node_name'
```

**해결방법**:
- Launch 파일에서 인수가 선언되었는지 확인
- 올바른 파일을 사용하는지 확인 (`bag_replay_tool.launch.py` 권장)

### RViz 실행 안 됨

```bash
$ ros2 launch bag_replay_tool_ros2 bag_replay_tool_advanced.launch.py use_rviz:=true
[ERROR] Package 'rviz2' not found
```

**해결방법**:

```bash
sudo apt-get install ros-humble-rviz2
```

---

## 📋 설정 파일 위치

| 파일 | 경로 |
|------|------|
| **기본 Launch** | `src/Tools/bag_replay_tool_ros2/launch/bag_replay_tool.launch.py` |
| **최소 Launch** | `src/Tools/bag_replay_tool_ros2/launch/bag_replay_tool_simple.launch.py` |
| **고급 Launch** | `src/Tools/bag_replay_tool_ros2/launch/bag_replay_tool_advanced.launch.py` |
| **설치 위치** | `install/bag_replay_tool_ros2/share/bag_replay_tool_ros2/launch/` |

---

## 🔗 관련 명령

### ROS2 설정

```bash
# 환경 설정
source install/setup.bash

# 패키지 목록 확인
ros2 pkg list | grep bag_replay

# 사용 가능한 실행 파일 확인
ros2 run bag_replay_tool_ros2 --help

# Launch 파일 검증
ros2 launch --print-description bag_replay_tool_ros2 bag_replay_tool.launch.py
```

### 모니터링

```bash
# 실행 중인 노드 확인
ros2 node list

# 노드 정보 확인
ros2 node info /bag_replay_tool

# 토픽 확인
ros2 topic list

# 실시간 로그 확인
ros2 run bag_replay_tool_ros2 bag_replay_tool_node --verbose
```

---

## 📝 커스터마이제이션

### Launch 파일 수정 예시

**새로운 Launch 파일 생성** (`bag_replay_tool_custom.launch.py`):

```python
#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """Custom launch configuration"""
    
    # Bag replay tool
    bag_replay_node = Node(
        package='bag_replay_tool_ros2',
        executable='bag_replay_tool_node',
        name='my_custom_tool',
        namespace='/',
        output='screen',
        log_level='debug',  # 디버그 로그 활성화
    )

    return LaunchDescription([bag_replay_node])
```

**실행**:

```bash
ros2 launch bag_replay_tool_ros2 bag_replay_tool_custom.launch.py
```

---

## ✅ 체크리스트

패키지를 처음 사용할 때 확인사항:

- [ ] ROS2 설치 확인
- [ ] 패키지 빌드 완료
- [ ] 환경 변수 설정 (`source install/setup.bash`)
- [ ] Launch 파일 권한 확인 (실행 가능)
- [ ] 필수 의존성 설치
  - [ ] rclpy
  - [ ] rosbag2_py
  - [ ] PyQt5
- [ ] 고급 기능 사용 시
  - [ ] RViz: `ros2 package list | grep rviz2`
  - [ ] 클록 브릿지: `ros2 package list | grep topic_tools`

---

## 🎓 학습 순서

1. **기본 사용**: `bag_replay_tool_simple.launch.py` 실행
2. **인수 학습**: `bag_replay_tool.launch.py` 커스터마이징
3. **고급 기능**: `bag_replay_tool_advanced.launch.py` 탐색
4. **커스터마이징**: 자신의 launch 파일 작성

---

**최종 업데이트**: 2026-01-28
**버전**: 2.0.0
