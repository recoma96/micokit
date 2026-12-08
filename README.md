# micokit

**MI**di **CO**mposition tool**KIT**


미디 임포트 시, 일부 전처리 작업을 도와줄 자동화 데스크탑 앱 프로젝트

## 개요


이 프로젝트는 과거 FL Studuio와 MuseScore 4 간의 MIDI 데이터 처리 과정에서 발생한 CC64 관련 문제를 해결하기위해 개발했던 [알고리즘 프로젝트](https://github.com/recoma96/pcfl) 의 정신적 후속작입니다.

기존 프로젝트의 코드나 구조를 직접 계승하지는 않지만, 작곡 과정에서 발생하는 기술적 제약을 소프트웨어와 알고리즘을 통해 해결한다는 개발 철학을 계승합니다.

Velocity 데이터를 CC11로 복사하는 자동화 기능을 시작으로, 장기적으로는 MIDI 데이터 가공, 작곡 워크플로우 자동화 및 화성 분석을 지원하는 도구로 발전시키는 것을 목표로 합니다.

## 기술 스택

* UI: Python/PySide6
    * React나 Tauri 같은 Typescript 기반을 사용하지 않는 이유는, UI에 집중하지 않을 뿐더러 3개 이상 언어를 괸리하기에는 복잡할 것으로 판단했기 때문입니다.
* Backend: Python (필요시 Rust 변환 예정)



## 세팅 방법

### 사전 준비

- Python 3.14 이상
- [uv](https://docs.astral.sh/uv/) (패키지 및 가상환경 관리)

uv가 없다면 먼저 설치합니다.

```powershell
# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 의존성 설치

저장소를 클론한 뒤 프로젝트 루트에서 실행합니다.

```bash
uv sync
```

`.venv` 가상환경이 만들어지고, 앱 의존성(PySide6)과 개발 의존성(pytest, pytest-qt)이 함께 설치됩니다.

### 의존성 추가

```bash
uv add <패키지명>          # 앱 의존성
uv add --dev <패키지명>    # 개발/테스트 전용 의존성
```

## 실행 방법

```bash
uv run micokit
```

또는

```bash
uv run python -m micokit
```

## 테스트 방법

```bash
uv run pytest
```

자주 쓰는 옵션:

```bash
uv run pytest -v                          # 테스트별 결과 상세 출력
uv run pytest tests/test_main_window.py   # 특정 파일만 실행
uv run pytest -k increment                # 이름에 "increment"가 포함된 테스트만 실행
```

UI 테스트는 [pytest-qt](https://pytest-qt.readthedocs.io/)의 `qtbot` 픽스처를 사용합니다. 테스트 중에는 `QT_QPA_PLATFORM=offscreen`이 설정되어 실제 창이 뜨지 않으므로, 화면이 없는 CI 환경에서도 그대로 실행됩니다.
