## V2.2 — promoção para produção (19/12/2026)
- Douglas relatou afinador validado e autorizou a promoção. Produção: commit 6bc9df0, blob 72c327a997714e130d58df4d17ac05da4c232a9c; base experimental aprovada 7ca37f8a1921563ab6a9d8a1a9cbbf6136d15b82, mantida no teste. Rollback anterior index.html: 65481182ff3af368ee50784ced0e6e8685a76395 (histórico Git).
- Adaptação cirúrgica da base aprovada: robots/googlebot index,follow; canonical raiz mantido; GA4 versão/build 2.2 e ambiente produção; URLs alternativas de registros/relatórios apontam para raiz oficial, metadados de versão ajustados. Links curtos do Worker externo não foram alterados. O afinador compartilha a própria página com ?afinador=1; associação MP3 opt-in, timbre, motor e DSP mantidos. Sem alteração no SW, indexUV.html, assets, audio/ ou Cloudflare R2.
- Validação técnica: reversão exata das 8 substituições ao HTML experimental, 93 scripts JavaScript compilados + 2 JSON válidos, 480 IDs de MP3 R2 presentes, 6 coros embutidos preservados, dados-base e 24 scripts de cargas verificados iguais à produção anterior; 90 dos 95 blocos script iguais ao teste (5 somente identificação/URLs). Teste simulado de abrir_afinador com 3 origens (inicio/metronomo/link), uma emissão por abertura e parâmetros ambiente=producao, versao_guia=2.2, versao_build=V2.2.
- GitHub Actions SEO run 50545819491 e Pages run 50545818565 concluídos com sucesso. Conferência no navegador real da raiz com ?afinador=1: afinador abriu direto, 440 Hz, microfone desligado, ícone de compartilhar; robots/googlebot index,follow, canonical correto, tag GA presente. Recepção no painel do GA4 não confirmada; acompanhar em Tempo real. Não implica validação acústica de todos os MP3s; reconstrução dos defeituosos continua pendente.
- Pasta audio/ preservada no Git e excluída apenas do artefato do Pages via _config.yml. Não excluir sem análise/decisão separada.

## V2.2 — compartilhamento do afinador (19/12/2026)
- Experimental: commit f499908, blob 7ca37f8a1921563ab6a9d8a1a9cbbf6136d15b82. Ícone de compartilhamento no cabeçalho do afinador, ao lado de Fechar. Abre compartilhamento nativo quando disponível; caso contrário copia o link (com confirmação visual), ou oferece cópia manual.
- Link limpo `?afinador=1` usa a própria página (teste enquanto experimental); não inclui hino, registro, hash, frequência ou áudio. Abre diretamente o afinador, sem solicitar microfone, com origem_acesso=link; consome o parâmetro após abrir. Evento `compartilhar_afinador` com método nativo/copiar.
- Testes locais simulados aprovados: URL limpa em teste/produção, compartilhamento nativo, cópia, cancelamento e abertura direta. Sintaxe JS válida; 94 scripts idênticos, mudanças apenas no CSS e script de ferramentas V2.2, reversão exata à base anterior. Validação visual/nativa no celular pendente. Produção, motor e mídias intactos.

## V2.2 — identificação do atalho Afinador (19/12/2026)
- Experimental: commit c13bc5e, blob 75f452d38738f99d0939e90c1c8396b7ba4f9157. No metrônomo, o botão Afinador mantém o ícone e exibe o rótulo abaixo, dentro do próprio botão; altura de 31 px preservada, largura de 46 px (43 px em telas estreitas), junto a Padrão.
- Alterações limitadas às três regras CSS do atalho e à inserção de um span no botão existente; sintaxe JS validada, 94 dos 95 scripts idênticos e reversão exata ao blob anterior. A ação do botão e seu nome acessível permanecem os mesmos. Validação visual em celular pendente. Produção e funcionalidades não modificadas.

## V2.2 — acabamento proporcional dos botões (19/12/2026)
- Experimental: commit 4636c4e, blob 694a0b2152421e426e1d85d9bebbaae1dcfa3981. Mudança cirúrgica exclusivamente no CSS `guia-v22-style`: 3 colunas iguais quando Registros está disponível, 2 colunas iguais quando oculto, altura automática uniforme por linha, bordas e espaçamento proporcionais; texto pode quebrar em tela estreita; modo mídia mantém a faixa compacta. Selo e visibilidade de Registros preservados.
- Comparação integral antes/depois: somente o CSS referido mudou; todos os 95 scripts permanecem idênticos. Motor, mídia, partitura, afinador, Analytics e dados não alterados. Validação visual em celular pendente. Produção não modificada.

## V2.2 — afinador e partitura no modal (19/12/2026)
- Experimental: commit 5d509b7, blob 34cb976c233d49a48381124161dba2b6caf43fca. Base V2.1 preservada no histórico (23946992c2fe0383728ef65ddb9a84eaf604ab4c).
- Ferramentas Musicais após Relações Sugestivas: afinador cromático local, referência Lá de 430 a 450 Hz (440 padrão), instrumentos em Dó, Si♭, Mi♭, Fá; atalho compacto ao lado de Padrão no metrônomo. A abertura pausa metrônomo/MP3 local sem alterar motor; microfone só após clique, tracks encerrados ao fechar/sair da página; sem envio ou gravação de som.
- Modal: botão Partitura entre Letra e Compartilhar, usando o visualizador existente; Registros junto a Marcar hino chamado e Registrar observação somente quando há registros. Reutiliza IDs, ações e selo.
- GA4: abrir_partitura somente ao abrir visualizador (origem_acesso: modal/letra/metronomo; fallback desconhecido); abrir_afinador (inicio/metronomo), sem áudio ou informações da afinação. Versão GA 2.2, build V2.2 TESTE, ambiente teste.
- Validação local: 93 scripts originais, somente 2 com mudança de identificação da versão GA; 2 novos scripts isolados. 6 testes simulados V2.1 aprovados, 20 frequências harmônicas sintéticas de 27,5 a 1975,53 Hz em 44,1/48 kHz (erro máximo 0,266 cent nesses sinais), silêncio/ruído, referência e transposição. Validação acústica, layout real e recepção GA4 pendentes; não promover até validação. Produção, mídias, mapas e motor intactos.

## V2.1 — refinamento visual do metrônomo (19/12/2026)
- Teste: commit bac0fc5, blob 23946992c2fe0383728ef65ddb9a84eaf604ab4c. Alterado somente o CSS `guia-v21-controls`: chave ON/OFF mais discreta, volume do metrônomo em linha única com − / barra / + / porcentagem, volume associado em linha horizontal e ajuste fino visíveis apenas quando associados. Nota musical ancorada no lado esquerdo do cartão BPM, sem alteração da unidade musical.
- Produção permanece no blob 65481182ff3af368ee50784ced0e6e8685a76395; todos os 93 blocos script são idênticos à base V2.1, inclusive timbre e motor. Seis testes de regressão simulada passaram novamente. Publicação e layout responsivo ainda a conferir; não promover automaticamente.
- Afinador cromático: possibilidade discutida; sugere-se módulo independente com captura do microfone apenas mediante ação e permissão do usuário, análise local e calibração A4. Não implementado nesta alteração.

## Resultado da publicação — 19/12/2026
- GitHub Actions: Pages run 50535229281 concluído com sucesso; artefato real 137.760.184 bytes, anterior 1.311.912.767 bytes (−89,5%). SEO run 50535230540 concluído com sucesso. Nenhum MP3 removido do Git ou modificado no R2.
- Navegador após deploy: abertura mostra v2.1; rodapé Versão 2.1 / 19/12/2026; controles de volume na ordem visual correta (−, deslizador, +), associação OFF. Hino 95 reproduziu do R2, readyState=4, posição avançou de 0,15 para 4,91 s, sem associação; Coro 1 reproduziu MP3 embutido (duração 69,07 s) em teste pré-deploy. Não foi realizada escuta musical nem validação móvel. Não promover index.html nesta etapa.

## Retomada — 19/12/2026 — V2.1 (teste)
- Teste V2.1: blob `6ab4e975ff80787a34559710acf9927d5cba98cd` (commit 029168d). Correções exclusivamente visuais: rótulo de versão na abertura/rodapé e ordem −, controle de volume, +. Associação ao MP3 permanece desligada por padrão; timbre, código musical e dados mantidos.
- Produção: blob `65481182ff3af368ee50784ced0e6e8685a76395` (commit f510c62), restaurados apenas robots/googlebot para index,follow. A V2.1 NÃO foi promovida. SEO real do GitHub Actions aprovado no run 50535024281; canonical original preservado.
- Navegador (teste anterior à correção visual): Hino 95 — metrônomo sozinho, volume sem parar, associação ON com reprodução R2, OFF pausou áudio e manteve metrônomo em execução. Hino 96 — padrão OFF e MP3 independente. Seis regressões simuladas passaram novamente no HTML com SHA final. Escuta musical, dispositivos móveis e conferência de outros controles ainda pendentes.
- Pages: 242 MP3 legados, 1.177.819.441 bytes, mantidos no Git. `_config.yml` (commit 67b5a30) exclui somente `audio/` da publicação Jekyll. Motor ativo utiliza R2; API de auditoria permanece acessível; versões arquivadas com links diretos legados não devem depender de URLs Pages /audio/. Estimativa do restante bruto 176.396.900 bytes. Confirmar artefato e site publicados pós-build.
- Próxima etapa: validar visualmente a correção em desktop/celular, escutar metrônomo e MP3, testar navegação/partitura, coros e independência do áudio; solicitar aprovação explícita antes de promover V2.1. Não alterar MP3, SW, assets ou backups nesta etapa.

# Estado de retomada — 08/12/2026
- Arquivos enviados pelo usuário: produção V7.81.71 e teste V7.81.79. Confirmar versões reais no GitHub antes de editar.
- SHA Git observado antes desta atualização: index.html 582274416ce635484f9b1afb9b60753267036e7f; teste-multimidia.html 616f9c65dbaae887043a8c2f6afec088cff8b024.
- Correção SEO de index entregue ao usuário; publicação efetiva e indexação ainda não confirmadas.
- Documentos históricos têm cabeçalho de 03/12/2026 V7.81.69; não usar como estado atual.
- Prioridade autorizada: infraestrutura de continuidade e proteção. Não promover V7.81.79 automaticamente.
- Pendências: validar SEO real, estabelecer testes de integridade de todos os hinos, testar relatórios/compartilhamento e sincronismo MP3; H360 com ressalva histórica. Não presumir aprovação integral.
- Próxima etapa: implementar e testar verificação automatizada e configurar proteção efetiva da publicação. Nenhuma mudança musical autorizada nesta etapa.

## Retomada obrigatória do index — 08/12/2026
- O usuário informou que o arquivo corrigido está rodando no GitHub. A publicação foi relatada pelo usuário; SEO e funcionamento em navegador ainda precisam de verificação independente.
- Inventário remoto conferido nesta retomada: index.html (6.839.100 bytes, SHA 582274416ce635484f9b1afb9b60753267036e7f), teste-multimidia.html (6.892.319 bytes, SHA 616f9c65dbaae887043a8c2f6afec088cff8b024). Versões internas ainda não verificadas integralmente.
- Próximo passo exato: conferir a versão e SEO do index publicado, comparar com o teste sem substituir produção, verificar integridade de todos os hinos existentes e funcionalidades; depois validar compartilhamento, relatórios e sincronismo MP3. Registrar resultados e solicitar aprovação antes de promover o teste.
- Em qualquer novo chat, ler AGENTS.md e este STATUS primeiro. Documentos históricos não definem a versão vigente. Atualizar este arquivo a cada alteração, com SHA, versão, escopo, validações reais, pendências e próximo passo. Não depender da memória do chat.
