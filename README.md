# ytmp3

CLI para baixar vídeos e playlists do YouTube como arquivos MP3.

## O que faz?

**ytmp3** usa `yt-dlp` e `FFmpeg` para:
- Baixar áudio de vídeos do YouTube
- Converter automaticamente para MP3
- Organizar playlists em pastas
- Configurar bitrate de áudio

## Requisitos

- **Python 3.11+**
- **FFmpeg** (deve estar no PATH)

## Instalação

**1. Instale o FFmpeg:**
```bash
winget install Gyan.FFmpeg
```

**2. Instale o ytmp3:**
```bash
git clone <https://github.com/gaelos7k/ytmp3.git>
cd ytmp3
python -m venv .venv

# Ative o ambiente virtual (obrigatório!)
source .venv/Scripts/activate  # Git Bash / Linux / Mac
# OU
.venv\Scripts\activate.bat     # CMD Windows
# OU  
.venv\Scripts\Activate.ps1     # PowerShell

# Instale o projeto
pip install -e .
```

**Importante:** Sempre ative o ambiente virtual antes de usar:
```bash
source .venv/Scripts/activate  # Mostra (.venv) no prompt
```

## Uso

**Ative o ambiente virtual primeiro:**
```bash
source .venv/Scripts/activate
```

**Baixar um vídeo:**
```bash
ytmp3 "https://www.youtube.com/watch?v=VIDEO_ID"
```

**Baixar uma playlist:**
```bash
ytmp3 "https://www.youtube.com/playlist?list=PLAYLIST_ID"
```

**Opções principais:**
```bash
ytmp3 "URL" -o "C:\Música" -b 320k -m 10
```

| Opção | Descrição | Padrão |
|-------|-----------|--------|
| `-o, --output-dir` | Pasta de saída | `./downloads` |
| `-b, --bitrate` | Bitrate do áudio | `192k` |
| `-m, --max-items` | Limite de itens da playlist | `0` (ilimitado) |

**Sem ativar venv (alternativa):**
```bash
python -m ytmp3.cli "URL"
```

## Como funciona

1. **Verificação:** Checa se o FFmpeg está instalado
2. **Download:** Baixa o melhor áudio disponível usando `yt-dlp`
3. **Conversão:** FFmpeg converte para MP3 com o bitrate especificado
4. **Organização:** Salva arquivos automaticamente organizados

**Estrutura de saída:**
```
downloads/
├── Nome do Vídeo.mp3              # Vídeo único
└── Nome da Playlist/              # Playlist
    ├── 1 - Primeiro Vídeo.mp3
    └── 2 - Segundo Vídeo.mp3
```

## Desenvolvimento

```bash
pip install -e ".[dev]"
pytest
```

## Troubleshooting

**Comando `ytmp3` não encontrado:**
```bash
# Certifique-se que o venv está ativo
source .venv/Scripts/activate
# Deve mostrar (.venv) no prompt
```

**Warnings do yt-dlp sobre JavaScript:**
- São avisos, não erros
- Download funciona normalmente
- Ignore ou instale deno: `winget install DenoLand.Deno`