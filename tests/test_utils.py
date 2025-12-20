import shutil


def test_check_ffmpeg_exists():
    assert shutil.which("ffmpeg") is not None, "FFmpeg deve estar instalado para os testes"
