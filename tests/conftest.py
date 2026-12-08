import os

# 테스트 중 실제 창을 띄우지 않음 (CI 등 디스플레이 없는 환경에서도 동작)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
