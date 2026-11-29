# SillyTavern Pastel Menu

PC·모바일용 파스텔 터미널 메뉴판 디자인 템플릿입니다. 실리태번이나 서버 관리 기능을 설치하는 프로그램은 아닙니다.

## 특징

- PC: 좌우 테두리, 가운데 정렬, 2열 메뉴
- 모바일: 가로 구분선, 1열 메뉴
- 76열 기준 자동 전환, 파스텔 색상, 정지형 고양이와 꽃 장식
- 공통 JSON 설정으로 양쪽 메뉴를 편집
- Python 3 표준 라이브러리만 사용, 관리자 권한 불필요

## 설치 및 실행

Git과 Python 3이 설치된 터미널에서 실행합니다. Linux, macOS, Termux 및 SSH로 연결한 Linux 서버에서 사용할 수 있습니다. Termux에 필요한 경우 먼저 `pkg install python git`을 실행합니다.

```sh
git clone https://github.com/bongbong11/SillyTavern-Pastel-Menu.git
cd SillyTavern-Pastel-Menu
sh install.sh
```

현재 셸에서 명령어가 인식되지 않으면 다음을 실행합니다.

```sh
export PATH="$HOME/.local/bin:$PATH"
menu
```

매번 입력하지 않으려면 사용하는 셸의 시작 파일(예: Bash는 ~/.bashrc, Zsh는 ~/.zshrc)에 위 export 줄을 추가합니다. Fish 등 다른 셸은 해당 셸의 PATH 설정 방법을 사용하세요. 설치 스크립트는 셸 설정을 자동 수정하지 않으며 기존 menu 명령이나 설치 폴더를 덮어쓰지 않습니다.

```sh
menu
menu --mode pc
menu --mode mobile
menu --mode mobile --width 36 --preview
```

설치 없이 사용하려면 압축을 풀거나 복제한 폴더에서 `python3 menu.py`를 실행하세요. Windows PowerShell에서는 Python 설치 후 해당 폴더에서 `py -3 menu.py`를 실행합니다. Windows에서 menu 단축 명령이 필요하면 아래 함수의 경로를 실제 절대 경로로 바꿔 PowerShell 프로필에 추가할 수 있습니다. 기존 menu 명령이 없는지 먼저 Get-Command menu -ErrorAction SilentlyContinue 로 확인하세요.

```powershell
function menu { py -3 'C:\path\to\SillyTavern-Pastel-Menu\menu.py' @args }
```

ANSI 색상과 한글을 지원하는 터미널을 권장합니다. 글꼴에 따라 특수문자의 폭이 달라질 수 있습니다.

## 메뉴 편집

설치판은 ~/.local/share/pastel-menu/config.json, 설치 없이 실행하는 경우는 프로젝트 폴더의 config.json을 수정합니다. 번호 0은 종료용입니다. 예시 항목은 실제 명령어에 연결되어 있지 않습니다.

## 추천 기능 (선택 사항)

| 분류 | 예시 |
|---|---|
| 실리태번 | 실행, 종료, 재시작, 상태 확인 |
| 업데이트 | 설치 버전 확인, 업데이트 |
| 시스템 | CPU, 메모리, 디스크, 가동 시간 |
| 로그 | 최근 오류, 실시간 로그 |
| 백업 | 채팅, 캐릭터, 프리셋, 로어북, 설정 백업 및 복원 |
| 확장 | 설치 목록, 업데이트 |
| 빠른 실행 | 사용자 지정 명령 및 스크립트 |
| 디자인 | 색상, 장식, PC·모바일 모드 |

실제 기능은 운영 환경에 따라 다르며 기본 탑재되어 있지 않습니다.

## AI에게 요청할 문장 예시

이 저장소 링크 또는 다운로드한 파일을 AI에게 제공하고 다음 문장을 사용하세요.

> 이 디자인 템플릿으로 내 환경에 맞는 실리태번 관리 메뉴판을 만들어 줘. 먼저 운영체제, 설치 경로, 실행 방식과 기존 관리 명령을 확인해 줘. 파스텔 색상, 고양이와 꽃, 가운데 정렬, PC용 테두리와 2열, 모바일용 1열, 자동 전환을 유지하고 메뉴 항목과 기능은 두 버전에서 공통으로 관리해 줘. 실행 상태, 업데이트, 시스템 정보, 로그, 백업, 확장 관리 중 내 환경에 적합한 기능을 추천하고 내가 선택한 기능을 연결해 줘. 어느 경로에서든 menu 명령으로 실행되게 해 줘. 기존 설정이나 보안을 임의로 변경하지 말고 필요한 추가 설치와 권한을 설명해 줘. 재시작, 업데이트, 복원, 삭제 등 상태를 변경하는 작업에는 실행 전 확인을 추가해 줘.

비밀번호, 개인키, 인증 토큰은 전달하지 마세요. AI의 실제 실행 가능 범위는 환경과 접근 권한에 따라 다릅니다.

## 삭제

복제한 폴더에서 `sh uninstall.sh`를 실행하면 설치된 단축 명령만 제거합니다. 사용자 설정은 보존합니다. 필요하면 백업 후 ~/.local/share/pastel-menu 폴더를 직접 삭제하세요. 수동으로 추가한 PATH 또는 PowerShell 함수는 직접 제거하세요.

이 프로젝트는 비공식 디자인 템플릿이며 실리태번 본체와 별개입니다.
