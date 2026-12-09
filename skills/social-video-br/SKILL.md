---
name: social-video-br
description: Use para pesquisar tendências atuais no Brasil, criar um roteiro original em português brasileiro, renderizar um vídeo vertical MP4 e preparar publicações para TikTok, Instagram Reels e YouTube Shorts. Use também quando pedirem um vídeo curto completo a partir das tendências ou a publicação de um vídeo já aprovado.
---

# Social Vídeo Brasil

Comando no Codex: `$social-video-br Pesquise as tendências do Brasil e prepare um vídeo para TikTok, Reels e Shorts.`

Por padrão, faça pesquisa, roteiro, renderização e preparação para as três redes, em português brasileiro. Quando o pedido delimitar etapas, público, nicho, duração ou redes, siga esse recorte. A preparação termina com os arquivos prontos para revisão. A publicação é uma etapa opcional do mesmo fluxo.

## Ciclo de produção

1. **Pesquisar na data da execução.** Abra [as fontes e os critérios de evidência](references/pesquisa.md). Para TikTok, use a skill existente `tiktok-trends-br` como base de pesquisa e preserve seu fluxo independente. Se ela não estiver instalada, procure `skills/tiktok-trends-br/SKILL.md` no mesmo repositório ou use as fontes desta skill. Leia os perfis pertinentes em [TikTok](references/profiles/tiktok/SKILL.md), [Instagram](references/profiles/instagram/SKILL.md) e [YouTube](references/profiles/youtube/SKILL.md). Registre fonte, data de consulta, data ou janela observada, região e sinal por rede. Compare até três temas e explicite por que o escolhido serve ao público. Quando houver lacunas, avance com a melhor evidência disponível e marque as adaptações.
2. **Escrever e planejar.** Crie um roteiro original que mostre logo a promessa, apresente uma ação ou exemplo e termine com um resultado. Entregue falas ou texto em tela com intervalos, instruções visuais e chamada final. Use mídias próprias, geradas ou licenciadas para o uso pretendido. Registre origem e direitos da mídia. Música de uma plataforma requer verificação para uso em cada destino. Uma trilha própria ou silêncio permite reutilizar o MP4.
3. **Renderizar.** Detecte o ambiente e os executáveis de fato disponíveis. Use [produção local](references/producao.md) para Termux e outros ambientes com FFmpeg, ou um editor disponível. Gere um MP4 limpo, sem marca-d'água de plataforma. Valide dimensões, duração, codecs e decodificação e examine quadros do início, meio e fim para ler os textos na escala de celular. Gere SRT quando houver falas ou texto narrativo sincronizado.
4. **Empacotar.** Em um diretório novo no workspace ou no destino pedido, entregue MP4 reproduzível, pesquisa com fontes, roteiro editável e publicações editáveis por plataforma. Inclua capa ou indicação de quadro, gancho, legenda ou título e descrição, hashtags pertinentes, ajustes por rede e o status real. Reaproveite o MP4 quando as diferenças estiverem nos metadados. Exporte variantes quando a edição, idioma ou direitos exigirem.
5. **Publicar ou agendar quando solicitado.** Siga [publicação](references/publicacao.md). Use apenas uma integração conectada e capaz do envio orgânico solicitado ou entregue o fluxo manual. Confirme conta, vídeo, texto, visibilidade e horário aplicável antes de enviar. Uma execução recorrente deve preparar cada prévia para aprovação.

Atribuição dos perfis em [origens](references/atribuicao.md).
