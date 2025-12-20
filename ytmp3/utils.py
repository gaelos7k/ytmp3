import shutil
import sys
from rich.console import Console

console = Console()


def check_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        console.print("[bold red]Error:[/bold red] FFmpeg not found in PATH.", style="bold")
        console.print("\n[yellow]FFmpeg is required to convert audio to MP3.[/yellow]")
        console.print("\n[cyan]To install FFmpeg on Windows:[/cyan]")
        console.print("  1. Download from: https://www.gyan.dev/ffmpeg/builds/")
        console.print("  2. Extract the archive to a folder (e.g., C:\\ffmpeg)")
        console.print("  3. Add the bin folder to your PATH environment variable")
        console.print("     (e.g., C:\\ffmpeg\\bin)")
        console.print("\n[cyan]Alternative (using winget):[/cyan]")
        console.print("  winget install Gyan.FFmpeg")
        console.print("\n[cyan]Alternative (using Chocolatey):[/cyan]")
        console.print("  choco install ffmpeg")
        sys.exit(1)
