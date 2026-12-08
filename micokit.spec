# PyInstaller 빌드 설정
# 빌드: uv run pyinstaller micokit.spec --noconfirm
# 결과: dist/micokit/micokit.exe

import os

ROOT = SPECPATH  # 이 파일이 있는 폴더 (PyInstaller가 제공)

a = Analysis(
    [os.path.join(ROOT, "src", "micokit", "__main__.py")],
    pathex=[os.path.join(ROOT, "src")],
    datas=[
        # QSS, SVG 아이콘 등 런타임에 읽는 파일들
        (os.path.join(ROOT, "src", "micokit", "resources"), os.path.join("micokit", "resources")),
    ],
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="micokit",
    icon=os.path.join(ROOT, "assets", "icon.ico"),  # 실행 파일 아이콘
    console=False,  # 실행 시 검은 콘솔 창을 띄우지 않음
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    name="micokit",
)
