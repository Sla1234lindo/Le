# Produção local

Em Android, detecte Termux por `uname -o` e `command -v pkg`. Verifique `python3`, `ffmpeg`, `ffprobe` e os codificadores com `ffmpeg -encoders`. No Termux, os pacotes gratuitos `python` e `ffmpeg` podem ser instalados com `pkg install python ffmpeg`, conforme as permissões do ambiente. ImageMagick ou Pillow são opcionais para desenhar os quadros. O comando `termux-tts-speak` reproduz uma voz no Android e pode depender do app complementar Termux:API; para usar narração no MP4, obtenha um arquivo de áudio de um gravador ou sintetizador local capaz de exportar.

A referência de entrega é 1080 × 1920, 30 fps, H.264/yuv420p e AAC. Para um vídeo curto sem material gravado, produza imagens originais para cada cena. Para manter o texto legível, prefira 1080 × 1920 na origem e guarde margens superior, inferior e direita suficientes para a interface. Valide nos apps quando houver acesso. Sem narração, todo o sentido do roteiro deve estar legível em tela.

O renderizador gratuito recebe JSON com cenas estáticas e áudio opcional. Os caminhos de mídia são relativos ao manifesto. Passe uma trilha mixada quando houver voz e música. O script produz silêncio quando o áudio é omitido. Em vídeo com fotos e texto, prepare cada quadro com a composição final. Para clipes animados, narração que exige sincronização fina ou montagem mais complexa, use FFmpeg diretamente ou um editor disponível.

```json
{
  "scenes": [
    {"image": "gancho.png", "seconds": 3},
    {"image": "passo.png", "seconds": 7},
    {"image": "resultado.png", "seconds": 5}
  ],
  "audio": "mix.wav"
}
```

Execute `python3 /caminho/da/skill/scripts/renderizar.py manifesto.json vertical.mp4`. Valide o arquivo com `ffprobe -v error -show_streams -show_format vertical.mp4` e a decodificação com `ffmpeg -v error -xerror -i vertical.mp4 -f null -`. Confira início, meio e fim via reprodução ou extração de quadros. Registre dimensões, duração e o que foi inspecionado.
