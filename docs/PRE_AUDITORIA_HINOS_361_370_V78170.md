# Pré-auditoria V7.81.70 — hinos 361–370 (03/12/2026)

**Estado: levantamento técnico, não implementação nem aprovação.** Base V7.81.69 mantida. Não alterar index.html, indexUV.html, sw.js, hinos 1–360, coros ou dados dos usuários. Fonte: [MSCX originais](https://github.com/eneiasramos/ccb-hinario-5-do/tree/master/do/musescore/xml), dez arquivos lidos nesta sessão. Tonalidades maiores inferidas pela armadura; conferir modo na leitura musical. BPM inicial proposto = arredondamento de mínimo + 0,88 × (máximo − mínimo), conforme metodologia histórica (não é BPM medido do MP3).

| Hino | Título | Tonalidade proposta | Compasso | Pulso | Mín.–máx. | Inicial proposto | PDF fonte |
|---|---|---|---|---|---|---:|---|
| 361 | Tudo entende o Salvador | Ré♭ maior | 6/4 | ♩ | 108–126 | 124 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-361.pdf) |
| 362 | Que bela herança! | Lá♭ maior | 9/8 | ♪ | 112–152 | 147 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-362-363.pdf) |
| 363 | Aos Teus pés estou, Senhor | Sol maior | 3/4 | ♩ | 54–72 | 70 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-362-363.pdf) |
| 364 | Os tempos já chegados são... | Dó maior | 4/4 | ♩ | 63–80 | 78 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-364.pdf) |
| 365 | Contrito, venho a Ti | Lá♭ maior | 3/4 | ♩ | 56–76 | 74 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-365.pdf) |
| 366 | Pela fé tereis vitória | Fá maior | 4/4 | ♩ | 69–88 | 86 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-366.pdf) |
| 367 | Ao que vive para sempre... | Ré maior | 3/4 | ♩ | 60–80 | 78 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-367.pdf) |
| 368 | Deus nos elegeu para Si | Sol maior | 4/4 e 3/4 | ♩ | 66–84 | 82 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-368.pdf) |
| 369 | Sentes bater em teu coração? | Mi♭ maior | 6/8 | ♪ | 120–138 | 136 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-369.pdf) |
| 370 | Têm os santos do Senhor | Mi♭ maior | 4/4 | ♩ | 69–88 | 86 | [PDF](https://github.com/eneiasramos/ccb-hinario-5-do/blob/master/do/pdf/hino-370-371.pdf) |

## Restrições e itens de validação

- Acervo JPG atual: 459 arquivos, até 360. Nenhum JPG 361–370 encontrado. PDFs compartilhados 362/363 e 370/371 precisam de recorte individual fiel; confirmar páginas, direitos de reprodução e permissão antes de publicar letras/partituras. Não reutilizar imagem de outro hino.
- MP3 existentes segundo o responsável: `https://pub-7199add30ab64a9dbb3534ca0f86ae57.r2.dev/audio/hino-N.mp3`. Tentativa de acesso individual aos dez arquivos nesta sessão não retornou dados de áudio; isso não demonstra indisponibilidade no navegador. BPM-base, duração, escuta, fermatas e retomadas não verificados. Não regenerar MP3.
- 362 e 369: pulso de colcheia; 147 e 136 colcheias/min correspondem a 73,5 e 68 semínimas/min respectivamente. Não usar conversão como BPM-base medido. 368: alterna 4/4 e 3/4, conforme MSCX; preservar alternância. 
- Base anterior: blob teste 2826bda1a2231b605447f7ee05b22926db95453f; produção 77d4cb420589e423d4c1d6fe345e2b295818a1bc; backup e87d3f115743e843bd3f0ddfd84a206d1047a8be.

## Curadoria inicial (candidatos; não integrados)

| Hino | Serviço | Evidência | Pendente |
|---|---|---|---|
| 362 | YouTube Music | [Vozes do Campo vol. 22](https://www.youtube.com/watch?v=T_RyJgOP-U0), início 08:48 | fim exato, escuta, disponibilidade no Music |
| 362 | Spotify | [Orquestra Sacra, álbum](https://open.spotify.com/album/0WxhpWmBXZicIyCdItwacM) | URL individual e escuta |
| 361 | Spotify | [Orquestra Sacra, álbum](https://open.spotify.com/album/7rwD58caIKcKhQCBobszf5) | URL individual e escuta |
| 365 | Spotify | [Orquestra Sacra, faixa individual](https://open.spotify.com/track/5p8DAFAohYHp4kX8lNK39k) | escuta |
| 367 | YouTube | [Orquestra Sacra, vídeo individual](https://www.youtube.com/watch?v=ToFMpKnDWVg) | escuta e incorporação |
| 369 | Spotify | [Trackify, ID candidato](https://trackify.am/track/2H6yv5ewvhzuxLxKRTsxzm/tempo) | confirmação direta no Spotify e escuta |

Demais combinações pendentes; não usar links genéricos nem fontes fora da política REV10.3.1. Nenhum link acima foi adicionado ao Guia.

## Próximo estado técnico

- Preparar e conferir JPG individuais, letras autorizadas com estrofes/coro/final, verificar áudio real e mídia externa; integrar somente ao teste-multimidia.html; testar regressão e dispositivos antes de solicitar aprovação.
- Este commit adiciona apenas este relatório. Não constitui carga publicada, versão implementada nem promoção.
