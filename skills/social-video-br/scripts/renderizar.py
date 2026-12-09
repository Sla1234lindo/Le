#!/usr/bin/env python3
"""Renderiza um MP4 vertical a partir de imagens e áudio opcional."""
import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

FPS = 30
SIZE = "1080:1920"


def arquivo_local(diretorio, valor):
    if not isinstance(valor, str) or not valor:
        raise ValueError("Informe um caminho de mídia no manifesto.")
    caminho = (diretorio / valor).resolve()
    if not caminho.is_file():
        raise ValueError(f"Mídia não encontrada: {caminho}")
    return str(caminho)


def renderizar(manifesto, destino):
    if not shutil.which("ffmpeg"):
        raise ValueError("FFmpeg necessário para a renderização.")
    if destino.suffix.lower() != ".mp4":
        raise ValueError("Use a extensão .mp4 no destino.")
    dados = json.loads(manifesto.read_text(encoding="utf-8"))
    cenas = dados.get("scenes") if isinstance(dados, dict) else None
    if not isinstance(cenas, list) or not cenas:
        raise ValueError("O manifesto deve incluir pelo menos uma cena em scenes.")

    entradas = []
    filtros = []
    total_quadros = 0
    for indice, cena in enumerate(cenas):
        segundos = cena.get("seconds") if isinstance(cena, dict) else None
        if (type(segundos) not in (int, float) or not math.isfinite(segundos)
                or segundos < 1 / FPS):
            raise ValueError(f"Cena {indice + 1}: informe uma duração de pelo menos 1/{FPS} s.")
        quadros = round(segundos * FPS)
        total_quadros += quadros
        imagem = arquivo_local(manifesto.parent, cena.get("image"))
        entradas += ["-loop", "1", "-framerate", str(FPS), "-i", imagem]
        filtros.append(
            f"[{indice}:v]trim=end_frame={quadros},setpts=PTS-STARTPTS,"
            f"scale={SIZE}:force_original_aspect_ratio=decrease,"
            f"pad={SIZE}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v{indice}]"
        )

    rotulos = "".join(f"[v{i}]" for i in range(len(cenas)))
    filtros.append(f"{rotulos}concat=n={len(cenas)}:v=1:a=0[video]")
    if "audio" in dados:
        entradas += ["-i", arquivo_local(manifesto.parent, dados["audio"])]
    else:
        entradas += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]

    destino.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".render-", dir=destino.parent) as pasta:
        temporario = Path(pasta) / "video.mp4"
        comando = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin",
            *entradas, "-filter_complex_threads", "2",
            "-filter_complex", ";".join(filtros),
            "-map", "[video]", "-map", f"{len(cenas)}:a:0",
            "-af", "apad", "-t", str(total_quadros / FPS),
            "-r", str(FPS), "-c:v", "libx264", "-threads", "4", "-preset", "veryfast",
            "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
            "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(temporario),
        ]
        subprocess.run(comando, check=True)
        temporario.replace(destino)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifesto", type=Path)
    parser.add_argument("destino", type=Path)
    args = parser.parse_args()
    try:
        renderizar(args.manifesto.resolve(), args.destino.resolve())
    except (OSError, ValueError, subprocess.CalledProcessError) as erro:
        parser.exit(1, f"Falha na renderização: {erro}\n")
    print(args.destino.resolve())


if __name__ == "__main__":
    main()
