# Lecture 13 · 메뉴, 툴바, 상태바

`QMainWindow`에 메뉴, 툴바, 상태바를 배치하고 메뉴, 툴바, 키보드에서 같은 `QAction`을 실행합니다. 마지막 예제에서는 Lecture 12의 `QFileDialog`를 다시 사용하여 UTF-8 텍스트 미리보기 앱을 만듭니다.

## 실행

기존 PyQt5 환경을 활성화하고 `workspace`에서 실행합니다. 각 파일은 독립적으로 실행할 수 있습니다.

```sh
python lec13/1.main_window.py
python lec13/7.text_preview.py
```

이 Mac에서는 `.venv_mac/bin/python lec13/7.text_preview.py`로 실행할 수 있습니다. 새 환경에서만 `python -m pip install PyQt5`가 필요합니다. 읽기 자료는 PyQt6와 PySide6도 사용합니다. 이 예제의 `QAction`은 `PyQt5.QtWidgets`에서 가져옵니다. macOS에서는 `Ctrl+L`에 해당하는 단축키가 일반적으로 `⌘L`로 표시됩니다. 실제 단축키는 메뉴에서 확인할 수 있습니다.

## 예제 순서

| 파일 | 확인할 동작 |
|---|---|
| `1.main_window.py` | 메뉴는 위에, 상태바는 아래에 보입니다. 창 크기를 바꾸고 중앙 위젯의 크기를 확인합니다. |
| `2.action.py` | 버튼을 한 번 누른 뒤 `Ctrl+L`을 누르면 같은 카운터가 한 번 더 증가합니다. |
| `3.menu_bar.py` | File > Show sample을 실행한 뒤 View > Preview > Clear preview로 지웁니다. File > Quit는 창을 닫습니다. |
| `4.checkable_action.py` | View > Word wrap을 켜고 끕니다. 창의 너비를 바꾸어 줄 바꿈의 차이를 확인합니다. |
| `5.status_bar.py` | Start demo를 누릅니다. 메시지가 있는 동안 진행률 표시가 잠시 가려지며, 오른쪽 완료 횟수는 계속 보입니다. Clear status message로 메시지만 지울 수 있습니다. |
| `6.tool_bar.py` | Show sample을 메뉴, 툴바, 단축키로 각각 실행합니다. Clear preview의 활성 상태가 메뉴와 툴바에 함께 반영됩니다. 툴바를 아래쪽에 놓거나 View > Preview tools로 숨기고 다시 표시합니다. |
| `7.text_preview.py` | File > Open, 툴바의 Open, `Ctrl+O` 또는 `⌘O`로 `samples/hello.txt`를 엽니다. 파일명 메시지가 사라진 뒤에도 문자 수가 보입니다. Cancel을 누르면 기존 내용과 문자 수가 유지됩니다. |

`7.text_preview.py`는 1 MiB 이하인 UTF-8 및 UTF-8 BOM 텍스트를 엽니다. 문자 수는 화면의 일반 텍스트를 `len()`으로 계산하며 줄 바꿈도 포함합니다. 파일을 읽을 수 없거나 크기 제한을 넘기면 경고를 표시합니다.

## 실습

`7.text_preview.py`에서 **Clear preview** 명령을 추가합니다.

1. `create_actions()`에서 `QAction`을 한 번 만들고 `Ctrl+L`과 슬롯을 연결합니다.
2. 같은 객체를 File 메뉴와 툴바에 추가합니다.
3. 슬롯에서 문서를 지우고 상태바에 `Preview cleared`를 2초간 표시합니다.
4. 샘플을 다시 열어 메뉴, 툴바, 단축키를 차례로 검사합니다. 실행 후 본문이 비어 있고 `0 chars`가 표시되어야 합니다.
5. 추가 도전으로 미리보기가 비어 있으면 Clear preview를 비활성화합니다. `preview.textChanged`와 예제 6의 `setEnabled()`를 참고합니다.

## 읽기 자료

- [세 가지 바의 역할](https://wikidocs.net/238256)
- [QAction](https://wikidocs.net/187217)
- [QMenuBar](https://wikidocs.net/187188)
- [QStatusBar](https://wikidocs.net/238608)
- [QToolBar](https://wikidocs.net/187145)
