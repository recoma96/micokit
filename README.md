# micokit


![](/doc-assets/main.png)


**MI**di **CO**mposition tool**KIT**


미디 임포트 시, 일부 전처리 작업을 도와줄 자동화 데스크탑 앱 프로젝트

## 개요

이 프로젝트는 과거 FL Studio와 MuseScore 4 간의 MIDI 데이터 처리 과정에서 발생한 CC64 관련 문제를 해결하기 위해 개발했던 [알고리즘 프로젝트](https://github.com/recoma96/pcfl) 의 정신적 후속작입니다.

기존 프로젝트의 코드나 구조를 직접 계승하지는 않지만, 작곡 과정에서 발생하는 기술적 제약을 소프트웨어와 알고리즘을 통해 해결한다는 개발 철학을 계승합니다.

Velocity 데이터를 CC11로 복사하는 자동화 기능을 시작으로, 장기적으로는 MIDI 데이터 가공, 작곡 워크플로우 자동화 및 화성 분석을 지원하는 도구로 발전시키는 것을 목표로 합니다.

## Before / After


![](/doc-assets/display.gif)


- **위 (Before)**: CC11을 마우스로 직접 그리는 모습
- **아래 (After)**: micokit으로 Velocity를 CC11에 바로 복사하는 모습


## 기술 스택

* UI: Python/PySide6
    * React나 Tauri 같은 TypeScript 기반을 사용하지 않는 이유는, UI에 집중하지 않을 뿐더러 3개 이상 언어를 관리하기에는 복잡할 것으로 판단했기 때문입니다.
* Backend: Python (필요시 Rust 추가 예정)

## 다운로드 (only windows)

1. [Releases](https://github.com/recoma96/micokit/releases)에서 최신 버전의 `micokit-<버전>-windows-x64.zip`을 내려받습니다.
2. 압축을 풀고 `micokit.exe`를 실행합니다. Python 등 다른 프로그램은 설치할 필요가 없습니다.

- `micokit.exe` 옆의 `_internal` 폴더는 실행에 필요하므로 함께 두어야 합니다.
- 처음 실행할 때 "Windows의 PC 보호" 경고가 나올 수 있습니다. 코드 서명이 되지 않은 앱이라 나오는 경고이며, **추가 정보 → 실행**을 누르면 실행됩니다.

## 사용 방법


### Velocity를 CC11로 복사하는 방법

1. 메인 화면에서 **미디파일 자동화 작업하러 가기**를 누릅니다.
2. **파일 첨부**로 MIDI 파일(`.mid`, `.midi`)을 고른 뒤 **업로드**를 누릅니다.
3. 트랙 목록에서 CC11을 넣을 트랙을 체크합니다.
4. 메뉴에서 **도구 → Velocity → CC11 복사**를 누릅니다.
5. CC11 값의 범위(최소~최대)를 정하고 **복사**를 누릅니다.
6. **파일 → 저장**(Ctrl+S)으로 원본 파일에 덮어쓰거나, **다른 이름으로 저장**(Ctrl+Shift+S)으로 새 파일에 저장합니다.

## 기능

### Velocity → CC11 복사

노트의 세기(Velocity)를 CC11(Expression) 값으로 바꿔 넣습니다. 악보 프로그램에서 셈여림을 Velocity로만 내보낸 MIDI를, CC11로 셈여림을 조절하는 음원에서 쓸 수 있게 합니다.

- 세기가 바뀌는 노트 바로 앞에 CC11을 넣고, 세기가 그대로이면 넣지 않습니다.
- 화음은 첫 음의 세기를 기준으로 합니다.
- Velocity(0~127)는 지정한 CC11 범위에 맞춰 비율대로 바뀝니다.
- 노트의 위치와 곡 길이는 바뀌지 않습니다.

## 주의사항 및 지원 환경

- **기존 CC11은 모두 지워집니다.** Velocity → CC11 복사를 실행하면 선택한 트랙에 있던 CC11은 지우고 새로 계산한 값으로 덮어씁니다.
- MuseScore 4에서 내보낸 MIDI 파일을 기준으로 만들고 확인했습니다. 다른 프로그램에서 내보낸 파일은 결과가 다를 수 있습니다.
- 한 트랙에 채널이 하나인 MIDI 파일을 기준으로 합니다. 한 트랙에 여러 채널이 섞여 있으면 결과가 정확하지 않을 수 있습니다.
- 지원 OS: Windows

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

`.venv` 가상환경이 만들어지고, 앱 의존성(PySide6, mido)과 개발 의존성(pytest, pytest-qt, pyinstaller)이 함께 설치됩니다.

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
uv run pytest -v                                    # 테스트별 결과 상세 출력
uv run pytest tests/test_copy_velocity_to_cc11.py   # 특정 파일만 실행
uv run pytest -k chord                              # 이름에 "chord"가 포함된 테스트만 실행
```

UI 테스트는 [pytest-qt](https://pytest-qt.readthedocs.io/)의 `qtbot` 픽스처를 사용합니다. 테스트 중에는 `QT_QPA_PLATFORM=offscreen`이 설정되어 실제 창이 뜨지 않으므로, 화면이 없는 CI 환경에서도 그대로 실행됩니다.

## 빌드 방법

[PyInstaller](https://pyinstaller.org/)로 Python 없이 실행되는 실행 파일을 만듭니다. 빌드 설정은 [micokit.spec](micokit.spec)에 있습니다.

```bash
uv run pyinstaller micokit.spec --noconfirm
```

빌드 결과는 `dist/micokit/` 폴더에 생성됩니다.

```
dist/micokit/
├── micokit.exe     # 실행 파일
└── _internal/      # Python 런타임, PySide6, 리소스 (실행에 필요)
```

- 배포할 때는 `dist/micokit/` **폴더 전체**를 압축해서 전달합니다. `_internal/` 폴더가 없으면 실행되지 않습니다.
- 사용자는 Python이나 uv를 설치할 필요 없이 `micokit.exe`만 실행하면 됩니다.
- 빌드는 배포할 OS에서 해야 합니다. Windows에서 빌드하면 Windows용 실행 파일만 만들어집니다.
- `build/`, `dist/` 폴더는 빌드할 때마다 새로 생성되며 Git에서 제외됩니다.

### 빌드 설정 요약 (`micokit.spec`)

| 항목 | 설정 |
|---|---|
| 진입점 | `src/micokit/__main__.py` |
| 포함 리소스 | `src/micokit/resources/` (QSS, SVG 아이콘, 메인 화면 그림, 오픈소스 라이선스 전문) |
| 실행 파일 아이콘 | `assets/icon.ico` |
| 콘솔 창 | 표시하지 않음 (`console=False`) |

## 스크립트

`scripts/` 폴더에는 앱 실행에는 필요 없고, 개발 중에 필요할 때만 실행하는 보조 스크립트가 있습니다.

### `scripts/make_icon.py`: 실행 파일 아이콘 생성

앱 아이콘 원본인 `src/micokit/resources/icon.svg`를 Windows 실행 파일용 `assets/icon.ico`로 변환합니다.

```bash
uv run --with pillow python scripts/make_icon.py
```

- **언제 실행하나**: `icon.svg`를 수정했을 때 실행합니다. 생성된 `assets/icon.ico`는 저장소에 포함되어 있으므로, 아이콘을 바꾸지 않았다면 실행할 필요가 없습니다.
- **하는 일**: SVG를 16, 24, 32, 48, 64, 128, 256px 크기로 각각 렌더링해 하나의 `.ico` 파일에 담습니다. 큰 이미지를 줄이지 않고 크기별로 직접 렌더링하기 때문에, 탐색기 아이콘이나 작업 표시줄처럼 작은 크기에서도 선명합니다.
- **`--with pillow`**: `.ico` 저장에 필요한 Pillow를 이 실행에서만 임시로 사용합니다. 앱 의존성에는 포함되지 않습니다.

아이콘 파일의 쓰임은 다음과 같습니다.

| 파일 | 용도 |
|---|---|
| `src/micokit/resources/icon.svg` | 원본. 앱 실행 중 창 제목 표시줄과 작업 표시줄 아이콘 |
| `assets/icon.ico` | `icon.svg`에서 생성. 빌드된 `micokit.exe` 파일의 아이콘 |

## 라이선스

[MIT License](LICENSE) © 2026 Rècoma(Ha Jeong Hyun)

배포하는 실행 파일에는 다음 오픈소스가 포함되어 있습니다. 각 라이선스 전문은 앱의 **About** 화면에서 볼 수 있습니다.

| 오픈소스 | 라이선스 |
|---|---|
| [Python](https://www.python.org/) | PSF License |
| [PySide6 / Qt](https://doc.qt.io/qtforpython-6/) | LGPL-3.0 |
| [mido](https://github.com/mido/mido) | MIT License |
| [packaging](https://github.com/pypa/packaging) | BSD-2-Clause |

MuseScore, Studio Pro, FL Studio는 각 소유자의 상표이며, micokit은 이들과 관련이 없습니다.

## 문제 신고

버그나 개선 사항은 [GitHub Issues](https://github.com/recoma96/micokit/issues)에 남겨 주세요.
