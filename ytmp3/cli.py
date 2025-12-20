import sys
from pathlib import Path

import typer
import yt_dlp
from rich.console import Console

from ytmp3.utils import check_ffmpeg

app = typer.Typer(help="Download YouTube videos and playlists as MP3")
console = Console()


@app.command()
def download(
    url: str = typer.Argument(..., help="YouTube video or playlist URL"),
    output_dir: Path = typer.Option(
        "./downloads",
        "--output-dir",
        "-o",
        help="Output directory for downloaded files"
    ),
    bitrate: str = typer.Option(
        "192k",
        "--bitrate",
        "-b",
        help="Audio bitrate (e.g., 128k, 192k, 320k)"
    ),
    max_items: int = typer.Option(
        0,
        "--max-items",
        "-m",
        help="Maximum number of playlist items to download (0 = no limit)"
    ),
):
    try:
        check_ffmpeg()
        output_dir.mkdir(parents=True, exist_ok=True)
        
        quality = bitrate.rstrip('kK')
        
        is_playlist = 'list=' in url.lower()
        
        if is_playlist:
            outtmpl = str(output_dir / "%(playlist_title)s" / "%(playlist_index)s - %(title)s.%(ext)s")
        else:
            outtmpl = str(output_dir / "%(title)s.%(ext)s")
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': outtmpl,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': quality,
            }],
        }
        
        if max_items > 0:
            ydl_opts['playlistend'] = max_items
        
        console.print("[bold cyan]Starting download...[/bold cyan]")
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        console.print(f"\n[bold green]✓ Download completed![/bold green]")
        console.print(f"Files saved to: [cyan]{output_dir.absolute()}[/cyan]")
        
    except yt_dlp.utils.DownloadError as e:
        console.print(f"\n[bold red]Download error:[/bold red] {e}")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        sys.exit(1)


def main():
    app()


if __name__ == "__main__":
    main()
