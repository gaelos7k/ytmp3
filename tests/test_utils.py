import shutil
from ytmp3.utils import check_ffmpeg


def test_check_ffmpeg_exists():
    assert shutil.which("ffmpeg") is not None, "FFmpeg deve estar instalado para os testes"
