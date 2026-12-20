from dataclasses import dataclass


@dataclass(frozen=True)
class OpenSourceLicense:
    """실행 파일에 함께 들어가는 라이브러리와 그 라이선스"""

    name: str
    license_name: str
    files: tuple[str, ...]      # resources/licenses/ 안의 전문 파일. 여러 개면 순서대로 이어서 보여 준다.


# 배포하는 실행 파일에 실제로 포함되는 것만 적는다. (pytest, pyinstaller 같은 개발용 도구는 제외)
OPEN_SOURCE_LICENSES: tuple[OpenSourceLicense, ...] = (
    OpenSourceLicense("Python", "PSF License", ("python-psf.txt",)),
    # LGPL-3.0은 GPL-3.0 조항을 바탕으로 하므로 GPL-3.0 전문도 함께 제공해야 한다.
    OpenSourceLicense("PySide6 / Qt", "LGPL-3.0", ("lgpl-3.0.txt", "gpl-3.0.txt")),
    OpenSourceLicense("mido", "MIT License", ("mido-mit.txt",)),
    # Apache-2.0과 BSD-2-Clause 중 하나를 고를 수 있으며, BSD-2-Clause를 따른다.
    OpenSourceLicense("packaging", "BSD-2-Clause", ("packaging-bsd-2-clause.txt",)),
)
