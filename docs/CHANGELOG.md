## V2.4.7 — promoção do afinador para produção (22/12/2026)
- Douglas aprovou expressamente a V2.4.7 experimental (“Aprovado”) e autorizou a promoção específica do afinador (“Sim”). Interface de teste confirmada no navegador: seletor obrigatório com destaque dourado e fonte de 13 px; cinco opções Dó, Si♭, Mi♭, Fá e Violão (6 cordas); microfone habilitado após seleção. O modo violão orienta tocar uma corda de cada vez; não reconhece acordes polifônicos completos. O motor aprovado inclui estabilização adaptativa e aquisição curta para cordas.
- Base de produção 21a7c5b6486fc27127ad4285a7059b1c2a308231, index 93651179a15b27d3ce9da235f1691816364852a8; novo index 2d5c284f7039f7401508728a4bf026e4cd33f87a. Teste aprovado 5fb07707cdfd39b5c1fa91869d409f4551df7c06 permanece intacto. Copiados apenas estilo e script das ferramentas V2.4.7 (mesma implementação, metadado ambiente produção), adicionado ID no atalho do rodapé preservando href afinador-online.html rastreável, e atualizados metadados de build/GA4. A página pública mantém título, canonical e index,follow, com descrições e instruções do violão atualizadas (novo blob 9ac7c991ff990a6555191c739c7d3a6bab9ece6c). O link de rodapé abre o afinador diretamente com JS e conserva a página pública como destino alternativo.
- Validação pré-publicação: reversão exata das 6 substituições no index e das 6 substituições na página pública; 94 scripts JS e 2 JSON válidos; 124 verificações sintéticas de reconhecimento, transposição, seis cordas, referências e filtro. DSP YIN, compartilhamento de hinos/relatórios de produção, acervo, mídias, feedback, PWA, SEO principal, SW e assets preservados. Não foram realizadas novas medições acústicas com microfone real. A versão pública permanece 2.4, build 2.4.7. Verificar implantação do Pages e caminhos públicos após commit.

## V2.4.7 experimental — legibilidade do seletor do afinador (22/12/2026)
- Douglas aprovou o destaque do seletor inicial, mas relatou o texto cortado no celular. Mantida fonte original de 13 px e lista com cinco opções; indicação inicial abreviada para “Selecione…” (rótulo Instrumento e mensagem completa permanecem), coluna do instrumento ampliada (1,35:1), controles alinhados e empilhamento só até 319 px. Contorno dourado persiste enquanto a seleção obrigatória estiver vazia, além do foco normal. 
- Base 947d1ae16cbd6105d45d5ea72488ab718c2940e9 (teste 72dd57312224634d4f697953425b639c0a31424d), novo blob 5fb07707cdfd39b5c1fa91869d409f4551df7c06. Diff cirúrgico de 5 substituições (CSS, atributo/placeholder e build); 94 scripts JS e 2 JSON válidos, DSP e demais handlers intactos. Estimativa de largura com fonte Liberation Sans Bold 13 px e reserva de 22 px para a seta aprovada de 280 a 768 px; validação visual no aparelho ainda necessária. Produção 93651179a15b27d3ce9da235f1691816364852a8 protegida. Não promover sem aprovação expressa.

## V2.4.6 experimental — seleção simplificada do afinador (22/12/2026)
- Douglas solicitou abandonar a lista extensa por instrumento/categoria e retornar à seleção simples de produção com o modo violão acrescentado. O único seletor contém “Selecione o instrumento” (inicial, sem escolha), Dó (C), Si♭ (B♭), Mi♭ (E♭), Fá (F), Violão (6 cordas). Os quatro valores e rótulos são idênticos aos da produção; nome Violão é específico da afinação de seis cordas, não genérico para todos os instrumentos de cordas. Mantida orientação de seleção antes de habilitar o microfone.
- Base e794e2b8d21ac099f14de7be3f4cf1ee77a3c0d8 (teste e193184786eb505f769c58df69d8ff80525a6ab3), novo blob 72dd57312224634d4f697953425b639c0a31424d; versão pública 2.4, build V2.4.6 TESTE. Diff reversível de 5 substituições restrito a seletor, mapa de transposições e build. 94 scripts JS e 2 JSON válidos; 101 verificações de opções/mapeamento e transposição aprovadas; código DSP, classificação, estabilizador, aquisição e handlers de V2.4.5 comparados integralmente e intactos. Atalho Afinador online, compartilhamento, layout, feedback e funcionalidades restantes preservados. 
- V2.4.5 foi publicada com sucesso (run Pages 51211589067) e seletor/rodapé validados no navegador; validação acústica real continua pendente. Produção 93651179a15b27d3ce9da235f1691816364852a8 protegida; sem edição do acervo, mídias, SEO, SW ou assets. Confirmar publicação e navegação do teste; não promover sem autorização expressa.

## V2.4.5 experimental — reconhecimento rápido e instrumentos por nome (22/12/2026)
- Douglas confirmou teste de cordas isoladas e acordes no violão; produção cromática respondia melhor. Comparação do código: produção e teste têm o mesmo detector YIN; produção exibiu a primeira frequência válida e o teste aguardava três quadros concordantes, além de rejeitar notas afastadas das seis cordas.
- Teste agora exibe a primeira leitura válida imediatamente, troca de alvo com dois quadros concordantes ou após 120 ms sem confirmação do alvo anterior, mediana de 3, suavização adaptativa (.68 acima de 7 cents, .35 abaixo), zona de atualização 1,05 cent e mínimo de 80 ms para atualizações da mesma nota; limpa após 270 ms sem resultado válido para o alvo. Aquisição do violão em janela recente de 4096 amostras (reserva original de 8192), intervalo mínimo 45 ms; demais instrumentos conservam janela e intervalo da produção. Mantém tolerância Afinado 4/5 cents. Para o violão, exibe corda solta mais próxima quando dentro de 100 cents; fora desse intervalo, exibe nota cromática sem atribuir corda. Não identifica acordes completos ou múltiplas notas; um som polifônico pode produzir uma nota detectada ou nenhuma leitura.
- Seletor existente, sem mudança de layout: Cromático / geral, Cordas (Violão, Violino, Viola, Violoncelo, Contrabaixo), Sopros (Flauta transversal, Clarinete em Si♭, Trompete em Si♭, Sax alto em Mi♭, Sax tenor em Si♭, Sax barítono em Mi♭, Trompa em Fá) e genéricos Si♭/Mi♭/Fá. Transposição automática conforme instrumento; nota escrita por classe, sem mudança na lógica de oitavas da versão de produção. Mantém seleção inicial explícita, referência e atalho do rodapé.
- Base c977adc0aba847b51639ef5c78a8ab2e99a048cc (teste 32b5e5b7c2b99feecc2248f28bbe5e23db2ee630), novo blob e193184786eb505f769c58df69d8ff80525a6ab3. Diff reversível 12 substituições, 94 JS e 2 JSON válidos. 993 asserções sintéticas de filtro/DSP/classificação/mapeamento e 18 de interface simulada aprovadas. Na sequência artificial ±6 cents, oscilação de saída máxima 1.27 cents pico a pico após aquisição; resposta a passo sustentado de 24 cents até aproximar-se a 2 cents em até 260 ms de quadros simulados. Ataques de cordas modelados (44,1/48 kHz) detectados em 55–80 ms com janela curta contra 120 ms da janela original nos instantes amostrados; isso não representa latência física do dispositivo. Seis acordes sintéticos, cinco apresentaram ao menos uma nota detectada; Sol maior do modelo não foi classificado por nenhum dos detectores. Não é reconhecimento harmônico. Validação acústica e de UX real ainda pendentes.
- Produção 93651179a15b27d3ce9da235f1691816364852a8 protegida; nenhum ajuste no acervo, metrônomo, MP3/R2, PWA, SEO, feedback, SW ou assets. Identificação de build V2.4.5 TESTE. Não promover produção sem autorização e teste real. 

## V2.4.4 experimental — restauração do atalho e republicação (22/12/2026)
- Douglas relatou ausência da nova seleção de instrumento e do link de afinador no rodapé. A implantação V2.4.3 falhou: Pages run 51093079544, job build 157768023705, HTTP 503 ao consultar metadados do repositório no Jekyll; run anterior 51092923973 cancelado. Navegador confirmou que o teste servido ainda mostrava o seletor V2.4.2 com Dó (C) pré-selecionado, incluindo Violão, não a opção inicial “Selecione o instrumento”. O link Afinador online existia na seção SEO/rodapé da produção, mas estava ausente no teste.
- Restaurado na mesma posição do teste, com href para teste-multimidia.html?afinador=1; clique comum abre o modal no próprio teste, com evento de abertura origem_acesso=rodape; clique modificado mantém navegação normal. Não direcionar usuários de teste à produção, que conserva seu link SEO original. Seletor, estabilizador, YIN e interface V2.4.3 preservados. Nenhum ajuste no layout ou arquivos de produção, SW, SEO, assets ou dados musicais.
- Base 8127c8b09deeaf06a4c03f3f905e07a905d09cc3, blob de teste anterior 66670619c6e9e19448423efb04567bf18963444f, novo blob 32b5e5b7c2b99feecc2248f28bbe5e23db2ee630; versão pública 2.4, build 2.4.4 TESTE. Diff reversível limitado a 5 substituições; 94 scripts JS e 2 JSON válidos, 8 verificações de clique normal/modificado e fallback aprovadas em simulação. Confirmação da publicação e teste real seguem pendentes; não promover produção sem autorização.

## V2.4.3 experimental — estabilização e orientação do afinador (22/12/2026)
- Relato de Douglas: leitura oscila excessivamente; deseja induzir a seleção de instrumento sem alterar a estrutura aprovada. O seletor existente abre sem uma escolha presumida, com “Selecione o instrumento”; microfone habilita após escolha. Mantidos modo Cromático / Dó (C), Violão (6 cordas), Si♭, Mi♭ e Fá, com exemplos nas transposições. A escolha feita pelo usuário é mantida ao reabrir durante a mesma sessão, sem persistência adicional.
- YIN e classificação de cordas intocados. Estabilizador comum a todos os modos: confirmação em três quadros consecutivos (intervalo mínimo 65 ms), mediana de cinco amostras em escala logarítmica de cents, suavização adaptativa, zona de atualização de 1,15 cent e intervalo mínimo de 125 ms entre atualizações da mesma nota. Nota breve discrepante não troca o alvo; leitura anterior só permanece até 320 ms sem confirmação do alvo, depois limpa em silêncio/ausência de resultado válido. Mudança de instrumento ou referência reinicia o filtro. Estado Afinado entra em até 4 cents e sai acima de 5; valores exibidos continuam derivados da frequência suavizada, não forçados a zero. 
- Commit do teste 44e2599a34f433e6f50a2986a18cc2ade4cad036, blob 66670619c6e9e19448423efb04567bf18963444f, base c745a696c479b81887b7ac7204db7244bf1c128c. Produção (blob 93651179a15b27d3ce9da235f1691816364852a8) intacta, comparação integral pós-commit confirmada. Diff reversível de 14 substituições, apenas seletor, estilo de botão desabilitado, estabilização, identificação de build e handlers do afinador. Sintaxe 94 JS e 2 JSON; 1480 asserções DSP/estabilizador e 16 asserções da interface simulada aprovadas. Na entrada sintética especificamente testada de oscilação ±6 cents, amplitude aparente no trecho estável foi 0 cent, sem bloquear correções sustentadas de 24 cents e novas notas. Esses resultados são de simulações, não testes acústicos de instrumentos reais.
- Validação pendente por Douglas em celular e instrumento real: ataque e decaimento, resposta às correções, troca de cordas, instrumentos de sopro e seleção inicial. Produção, dados musicais, metrônomo, MP3, R2, feedback, Analytics (exceto build de teste), SEO, sitemap, SW e assets sem alteração. Não promover produção sem autorização e validação.

## V2.4.2 experimental — violão no afinador (22/12/2026)
- Por solicitação de Douglas, acrescentada opção Violão (6 cordas) no seletor Instrumento existente. Sem novo painel, botões ou CSS; Dó (C) continua padrão e transposições Si♭, Mi♭ e Fá preservadas. Exibe nome da nota com cifra e oitava sonora (Mi E2, Lá A2, Ré D3, Sol G3, Si B3, Mi E4), frequência, cents e número da corda; reconhece automaticamente a corda solta mais próxima da afinação padrão, ajustada ao Lá de 430 a 450 Hz. Acima de 100 cents do alvo, não indica ajuste; solicita tocar corda solta. Não é afinador de acordes, não detecta múltiplas notas simultâneas, não há modo manual nem dicionário de acordes. Reconhecimento de harmônicos e ataque/ruído devem ser validados com violão real.
- `teste-multimidia.html` commit 2cf86f0ba200308ebfd4ea2f5e13922ce9f235cf, blob 33878a9fa86556a7edb971ad74512db6bdb3c387, base 9efa060388eee7a1872e23c5d02f042f66ab420f; `index.html` V2.4 blob 93651179a15b27d3ce9da235f1691816364852a8 verificado byte a byte e intacto. Diff reversível em nove substituições, lógica DSP e feedback intocados; sintaxe de 94 JS e 2 JSON aprovada, 244 asserções de classificação, limiar, referência, 36 sinais simulados (44,1/48 kHz), renderização, transposições, retorno cromático e silêncio aprovadas. Não houve gravação nem ensaio real de violão. Compartilhamento, Analytics (identificação build V2.4.2 TESTE), metrônomo, acervo, R2, SEO, sitemap e outros arquivos preservados.
- Aguardando publicação do teste e validação auditiva/visual por Douglas. Promover produção e ampliar conteúdo SEO por violão somente depois de validação e autorização expressa.

## V2.4 produção — feedback e avaliação de 30 dias (20/12/2026)
- Douglas validou a experiência experimental, confirmou o formulário publicado e o recebimento do teste de feedback, e autorizou expressamente a promoção. Produção mostra versão pública 2.4 (build 2.4.1); GA4 distingue `ambiente=producao`, `versao_guia=2.4` e `versao_build=V2.4.1`. `teste-multimidia.html` preserva o build 2.4.1 TESTE e as chaves locais independentes.
- No fim do índice, card Fale com o Guia com Muito útil / Bom / Pode melhorar, confirmação, Google Forms e e-mail; atalho ao formulário também em Sobre. Voto salvo por navegador/perfil por até 30 dias (fallback sessão/memória); não identifica uma pessoa nem constitui proteção antifraude. Eventos `avaliar_guia`, `abrir_formulario_feedback`, `clicar_email_feedback` sem texto pessoal. Cliques não comprovam envio de formulário ou de e-mail.
- Commit produção fdc2acd49492c4e0cb9341f2c8161a5cb6a52cbe, blob 93651179a15b27d3ce9da235f1691816364852a8; rollback/base e293b6c4046a652028e338d5328ab6751de1140a; teste 9efa060388eee7a1872e23c5d02f042f66ab420f. Diff reversível limitado ao CSS, HTML e script do feedback e à identificação da versão; leitura integral pós-commit idêntica à candidata. Os scripts existentes só mudaram nos 3 pontos de versionamento; sintaxe dos 4 scripts alterados/adicionados aprovada; 25 asserções simuladas aprovadas (opções, persistência, expiração, renovação, duplicidade, ambiente, storage, fallback, migração e eventos). Preservados integralmente os dados musicais, afinador, MP3, PWA, compartilhamento de produção, links SEO, robots/googlebot index,follow e canonical raiz. Nenhuma alteração em SW, assets, R2, indexUV ou página de teste.
- GitHub Actions da promoção: SEO 50658891290 e Pages 50658889530 iniciados; registrar conclusão conforme estado observado. Conferência real do feedback no site público, eventos GA4 e entrega de formulário/e-mail ainda dependem da validação subsequente. Próxima etapa musical permanece a reconstrução dos MP3, em separado desta promoção.

## V2.4.1 experimental — avaliação a cada 30 dias (20/12/2026)
- Douglas aprovou o intervalo de 30 dias por navegador/perfil, em lugar de uma avaliação por sessão. Persistência local com data e opção; botões bloqueados até expirar, incluindo recarga e reabertura. Após o prazo, liberação automática (timer, retorno de foco e troca de visibilidade). Atualização entre abas pelo evento storage. Chaves independentes de teste/produção. Voto legado da sessão migra sem novo evento, iniciando os 30 dias na migração por não possuir data. Fallback de sessão/memória quando o armazenamento local não estiver disponível; não é identificação de pessoa nem proteção contra limpeza de dados ou troca de navegador.
- Formulário e e-mail continuam sempre disponíveis. GA4 preservado (avaliar_guia, abrir_formulario_feedback, clicar_email_feedback); versão pública permanece 2.4, build interno 2.4.1 TESTE.
- Teste commit dc0afbdd1d946959662c476ed501ab233e159ec7, blob 9efa060388eee7a1872e23c5d02f042f66ab420f; base 925158923a9536fa998a953f2f00905ce43d59bc. Produção V2.3 blob e293b6c4046a652028e338d5328ab6751de1140a conferida byte a byte, intacta. Diff reversível limitado ao script de feedback e 3 identificações de build; 94 scripts JS e 2 JSON válidos, 32 asserções simuladas aprovadas (opções, recarga/nova aba, duplicidade, expiração e renovação, migração, separação de ambientes, eventos, armazenamento indisponível e entradas inválidas). Conteúdo experimental conferido após commit; sem alterar acervo, metrônomo, afinador, R2, SEO, SW ou assets.
- Douglas demonstrou visual da avaliação marcada no celular; formulário publicado, resposta de teste registrada e Douglas confirmou chegada da notificação. Planilha vinculada apresentada anteriormente; conferência da linha de teste na planilha e recepção dos três eventos GA4 ainda pendentes. Publicação Pages desta revisão e teste real do novo prazo pendentes. Promover index.html somente após validação e autorização expressa.

## V2.4 experimental — central de feedback (20/12/2026)
- Douglas criou e publicou o formulário Feedback — Guia do Hinário nº 5 e forneceu o link de participante https://forms.gle/tp7Z7zjy4zcyZKbh8. Abertura pública verificada sem login obrigatório; campos de categoria, funcionalidade, hino/coro, comentário e contato. Não submetida resposta real; vinculação de planilha e notificações ainda a confirmar pelo titular.
- Card discreto Fale com o Guia preservado e ampliado no fim do índice: três avaliações rápidas (Muito útil, Bom, Pode melhorar), agradecimento, link Enviar feedback (formulário oficial do projeto) e E-mail. Atalho ao formulário também em Sobre. Sem popup, cadastro ou coleta de texto em GA4. Avaliação única por sessão da aba via sessionStorage com chave distinta para teste/produção; fallback em memória quando armazenamento indisponível. Eventos `avaliar_guia` (avaliacao=muito_util/bom/pode_melhorar), `abrir_formulario_feedback` e `clicar_email_feedback`; cliques não equivalem a envios/recebimentos de formulário/e-mail. Número do hino informado no Forms, não preenchido automaticamente nesta revisão.
- Teste commit 84ca1b2809a106e254b514bf91be84b96b1f00e7, blob 925158923a9536fa998a953f2f00905ce43d59bc; base 45f9ac9fa7fe58370acc57650d3e33308fca2994. Produção V2.3 permanece no blob e293b6c4046a652028e338d5328ab6751de1140a. Identidade experimental 2.4 / V2.4.0 TESTE.
- Diff reversível, 94 scripts JS e 2 JSON válidos; 9 cenários simulados aprovados (3 escolhas, repetição/reabertura, armazenamento bloqueado, GA indisponível, atalhos Forms/e-mail, separação ambiente, valor anterior inválido). HTML conferido após commit. Sem alterações nos hinos/coros, MP3, motor, afinador, compartilhamento, SEO, SW, R2, assets ou index.html. Publicação Pages, visual em celular e recepção real GA4/Forms/Sheets/e-mail pendentes; promover somente após validação e autorização expressa.

## V2.3 produção — compartilhamento enxuto do afinador (19/12/2026)
- Douglas validou a apresentação no WhatsApp e solicitou eliminar as informações extras, autorizando expressamente a promoção após o ajuste. Mensagem agora contém somente 🎵 *AFINADOR CROMÁTICO ONLINE* e o link direto `?afinador=1`. Cópia automática/manual também contém título e URL. Sem encurtador Cloudflare nem alterações nos eventos GA4.
- Experimental: commit 8dd3c9800db837ed68bcb92124cf1a1a2a663b9b, blob 45f9ac9fa7fe58370acc57650d3e33308fca2994. Produção: commit d21bd004b537da6e9c8998786404d797e71297d0, blob e293b6c4046a652028e338d5328ab6751de1140a. Rollback produção: blob 041b70f42d9e63cdea03d27b58d8ec2642eaea0e.
- Alteração reversível restrita à função shareTuner em ambos os HTMLs; 93 scripts JS e 2 JSON válidos em cada página, dez cenários simulados aprovados (compartilhamento nativo, cópia, cancelamento, cópia manual e falha nativa em teste/produção). Conteúdo conferido após commit. Mantidos versão 2.3, build 2.3.1, SEO, PWA, afinador, motor musical, acervo e R2. Validação visual da mensagem simplificada no WhatsApp e conclusão do deploy Pages a conferir.

## V2.3 experimental — mensagem de compartilhamento do afinador (19/12/2026)
- Texto aprovado por Douglas: título 🎵 *AFINADOR CROMÁTICO ONLINE* (marcação de negrito para WhatsApp), descrição breve, identidade do Guia e chamada para acesso. Compartilhamento nativo mantém título/texto/URL; cópia automática ou manual inclui a mensagem completa. O endereço direto `?afinador=1` permanece; Cloudflare e eventos GA4 inalterados.
- Commit experimental b28db1a59c37a8d90f86c3a2de5ac622c4794de5, blob 299429cc1512fc575b00254a730a4f4c52bd0a2a; base eccb7b833c2618f0fec2c4ffff8e55806cc419a7. Produção permanece no blob 041b70f42d9e63cdea03d27b58d8ec2642eaea0e.
- Diff reversível limitado a três substituições em shareTuner; 93 JavaScript e 2 JSON válidos, quatro cenários simulados aprovados (nativo, cópia, cancelamento e cópia manual). Conteúdo conferido após commit. Aguarda teste real no WhatsApp e autorização para promover. Nenhuma alteração de versão pública, motor, dados musicais, assets, SEO, R2 ou Analytics.
- Recebimento real no GA4 de produção confirmado nas capturas de Douglas: abrir_afinador, conhecer_guia_afinador, abrir_partitura e compartilhar_afinador. Indexação da página pública ainda não confirmada.

## V2.3 produção — build interno 2.3.1, afinador independente (19/12/2026)
- Douglas autorizou a promoção do teste validado 5a24d9b787216199f83935da2e8d10230bea11c4 e solicitou versão pública curta V2.3. Tela de entrada, Sobre e rodapé mostram somente 2.3, também no teste; metadados técnicos e GA4 distinguem versao_guia=2.3 de versao_build=V2.3.1 (TESTE no experimental). Produção blob 041b70f42d9e63cdea03d27b58d8ec2642eaea0e, teste blob eccb7b833c2618f0fec2c4ffff8e55806cc419a7. Rollback: produção anterior f2add2fc8b9c9913d1eb1fd9b3f2a340b1876d16.
- Afinador externo, por link compartilhado ou página de busca, sem popup automático de instalação; botão Conhecer o Guia mostra-se apenas nesses acessos. Instalação normal do Guia, compartilhamento e eventos Analytics preservados, novo conhecer_guia_afinador. Comportamento validado no teste em desktop antes da promoção; validação pós-publicação em desktop confirmou afinador externo sem popup, botão Conhecer o Guia retornando ao índice com microfone desligado, versão 2.3 em Sobre, rodapé e tela inicial; entrada normal mantém popup. SEO #50553349264 e GitHub Pages #50553347904 concluídos com sucesso. Microfone/instalação nativa não acionados no teste pós-publicação; recebimento real GA4 a conferir.
- Promoção verificada estaticamente: 93 scripts JS e 2 JSON válidos em ambas as páginas, dados MULTIMIDIA, DSP do afinador e 480 URLs R2 idênticos à produção anterior. SEO: index,follow na raiz e noindex,follow no teste; canonical e links oficiais preservados, sem alterações em afinador-online.html, sitemaps, verificação Google, sw.js, assets, áudio ou partituras. Titular informou ter solicitado indexação no Search Console; inclusão nos resultados do Google ainda não confirmada.

## V2.3.1 experimental — acesso independente ao afinador (19/12/2026)
- Douglas concordou em não abrir automaticamente o convite de instalação do Guia para visitantes de links compartilhados e da página pública do afinador. Base do teste 97de764483cf43fcd225935e9650ca1599e32729; novo blob 5a24d9b787216199f83935da2e8d10230bea11c4. Produção V2.3 f2add2fc8b9c9913d1eb1fd9b3f2a340b1876d16 preservada.
- Remove a programação, diálogo secundário e handlers específicos de convite automático do afinador. Mantém fluxo de instalação e atualização pela interface principal. Exibe botão discreto "Conhecer o Guia" somente nas origens link/pagina_afinador; fecha o afinador, encerra o microfone e retorna ao índice. GA4 mantém abrir_afinador, compartilhar_afinador, abrir_partitura e instalacao_guia; novo evento conhecer_guia_afinador com origem_acesso. Recepção efetiva em GA4 não comprovada.
- Validação local do conteúdo: 93 scripts JS e 2 JSON válidos; DSP do afinador, bloco MULTIMIDIA e 480 URLs R2 idênticos à base; teste continua noindex,follow. Sem mudança na página de busca oficial, sitemap, index.html, sw.js, partituras, áudio ou dados musicais. Publicação experimental verificada: SEO #50551671188 sucesso, Pages #50551670132 build/deploy/report-build-status sucesso. Em desktop, acesso via origem pagina_afinador e via link abre afinador sem popup, mostra Conhecer o Guia; clique fecha afinador e retorna ao índice, microfone desligado; reabertura interna oculta o botão, e Abrir Guia na entrada tradicional mantém popup de instalação. Aguarda aprovação do titular para promoção à produção. Microfone e instalação nativa não acionados nesta validação.

## Google Search Console — verificação de propriedade (19/12/2026)
- Douglas forneceu o arquivo HTML de verificação google1e59819ee73ee55c.html. Adicionado sem alteração ao conteúdo na raiz do repositório para a propriedade de prefixo https://douphing.github.io/guia-hinario5/.
- Sem alterações em index.html, teste-multimidia.html, áudio, partituras, assets, service worker, sitemaps ou lógica do Guia. Validação final da propriedade e solicitação de indexação devem ser efetuadas pelo titular em sua conta do Search Console após o GitHub Pages publicar o arquivo.

## V2.3 produção — afinador online e instalação (19/12/2026)
- Promoção expressamente autorizada por Douglas a partir do teste V2.3 (blob 97de764483cf43fcd225935e9650ca1599e32729). Commit de publicação 3c2efafd86cb49105feec18b1d40534d6554fea7; index.html blob f2add2fc8b9c9913d1eb1fd9b3f2a340b1876d16. Versão oficial 2.3, com SEO/compartilhamentos/Analytics de produção. Rollback disponível no histórico: blob V2.2 72c327a997714e130d58df4d17ac05da4c232a9c.
- Alterações estritamente em index.html, afinador-online.html, sitemap.xml e sitemap.txt: página de afinador liberada com robots/googlebot index,follow, canonical próprio, CTA dirigido ao Guia oficial, link interno na raiz; ambos os sitemaps agora contêm as mesmas 11 URLs. Teste permanece noindex,follow; robots.txt preservado.
- Validação: diff reversível em relação ao teste aprovado (9 substituições de promoção/SEO), 93 scripts JS sintaticamente válidos, 2 blocos JSON válidos, 480 URLs distintas de hinos R2 preservadas; conteúdo dos quatro arquivos conferido após commit. Pasta audio, assets, sw.js, indexUV.html e dados musicais não modificados.
- GitHub Actions: Verificar SEO do Guia #50549014002 sucesso; GitHub Pages #50549013328 sucesso. Em navegador desktop no site publicado: canonical e index,follow da página do afinador confirmados, CTA abre Guia V2.3 de produção, popup de instalação exibido, Agora não mantém afinador aberto e fecha popup. Microfone não ativado no teste. Instalação nativa em dispositivo móvel e recepção real de eventos GA4 ainda dependem de verificação.
- Google Search Console: página tecnicamente liberada para rastreamento; solicitação manual de indexação ainda não confirmada por exigir sessão autorizada da propriedade. Não afirmar indexação/ranking antes da confirmação do Google.

## V2.3 experimental — popup original de instalação no afinador (19/12/2026)
- Douglas solicitou o popup automático do Guia em vez do convite no rodapé. Teste commit d55e6b5, blob 97de764483cf43fcd225935e9650ca1599e32729; base a0e7ec279385d9eb7f0edcfe5a21f26eb651e247. Produção V2.2 72c327a997714e130d58df4d17ac05da4c232a9c preservada.
- Remove convite do rodapé. Em acesso direto ?afinador=1 (link compartilhado ou página Afinador Online), após 700ms exibe a própria janela original #installPopup acima do afinador em diálogo próprio. Reutiliza os botões Agora não e Instalar Guia/Como instalar, conforme disponibilidade do prompt nativo. Sem instalação automática. Exibição suprimida em standalone, appinstalled identificado, recusa na sessão, microfone ativo/solicitação, fechamento antecipado ou atualização pendente. Acesso interno pelo índice/metrônomo não dispara convite adicional. Ao dispensar, restaura o popup ao DOM original e mantém afinador aberto.
- GA4: clique de instalação do popup do afinador mantém clicar_instalar_afinador e método nativo/manual; appinstalled conserva evento único instalacao_guia com origem_acesso=afinador quando associado à tentativa nativa recente. Manual não é confirmação de instalação; recepção real no GA4 e instalação em celular pendentes.
- Testes: 93 scripts JS compilados, 2 JSON válidos, 93 dos 95 scripts idênticos à base (mudanças apenas nos scripts de instalação e ferramentas; CSS/markup do convite); 11 cenários simulados de exibição/restauração + 6 do fluxo de clique nativo/manual/original. GitHub SEO 50548259275 sucesso; Pages 50548257909 build/deploy/report-build-status sucesso. Navegador real: abertura direta mostrou popup original, Como instalar mostrou orientações, Agora não restaurou DOM e afinador aberto com microfone desligado; rodapé removido; página Afinador Online também abriu o popup. Nenhuma instalação real executada.
- Página de busca segue noindex e sitemap sem alteração, aguardando aprovação V2.3. Produção, acervo, áudio, motor, DSP, SW e indexUV preservados.

## V2.3 experimental — divulgação do afinador e instalação (19/12/2026)
- Teste 5ed344b, blob a0e7ec279385d9eb7f0edcfe5a21f26eb651e247; base V2.2 experimental 7ca37f8a1921563ab6a9d8a1a9cbbf6136d15b82. Produção V2.2 segue no blob 72c327a997714e130d58df4d17ac05da4c232a9c. Versão pública exibida no teste 2.3, GA4 V2.3 TESTE.
- Convite opcional compacto no rodapé do afinador: Instalar Guia, dispensar nesta sessão, oculto quando modo standalone ou appinstalled identificado. Reutiliza beforeinstallprompt existente, oferece instruções manuais se indisponível. Nenhuma instalação automática nem alteração do manifesto/SW; app instalado abre a raiz oficial. Detecção de instalação fora do modo standalone não é universal.
- GA4: clicar_instalar_afinador (metodo=nativo/manual); instalacao_guia com origem_acesso=afinador somente para evento appinstalled associado a tentativa nativa recente (120s); instalação manual via menu não pode ser atribuída com certeza. abrir_afinador também registra origem_acesso=pagina_afinador quando aberta pelo link da nova página. Sem envio de áudio. Recepção real no painel GA4 e instalação real em celular pendentes.
- Página nova afinador-online.html (blob 7376b93d5b47805fe57a3baf5b67c9ee6fb08bea) com título/descrição, canonical próprio, OG, instruções úteis e CTA que abre o mesmo afinador experimental; noindex,follow em robots/googlebot até validação. Não indexar nem alterar sitemap na fase experimental. Após aprovação, trocar CTA para raiz oficial, publicar SEO index,follow, incluir endereço no sitemap, oferecer link rastreável no Guia oficial e solicitar rastreamento pelo Search Console; sem garantia de indexação/ranking.
- Validação: 93 scripts JS compilados e 2 JSON válidos; 90 de 95 blocos idênticos, cinco para versão/instalação/eventos/origem, dados-base de mídia/letras idênticos e DSP/motor preservados. Sete cenários de instalação simulada aprovados (manual, aceite, recusa, falha, standalone, dispensar, appinstalled); três cenários de atribuição aprovados. GitHub SEO run 50547350791 sucesso; Pages run 50547349445 sucesso. Navegador real: página publicada, clique abriu afinador com microfone desligado e convite visível, layout compacto conferido; noindex experimental confirmado. Não foi realizada instalação real. Produção, áudio/MP3, mapas, SW, ativos, sitemap e indexUV preservados.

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

## Retomada — 19/12/2026 — V2.1 (teste)
- Teste V2.1: blob `6ab4e975ff80787a34559710acf9927d5cba98cd` (commit 029168d). Correções exclusivamente visuais: rótulo de versão na abertura/rodapé e ordem −, controle de volume, +. Associação ao MP3 permanece desligada por padrão; timbre, código musical e dados mantidos.
- Produção: blob `65481182ff3af368ee50784ced0e6e8685a76395` (commit f510c62), restaurados apenas robots/googlebot para index,follow. A V2.1 NÃO foi promovida. SEO real do GitHub Actions aprovado no run 50535024281; canonical original preservado.
- Navegador (teste anterior à correção visual): Hino 95 — metrônomo sozinho, volume sem parar, associação ON com reprodução R2, OFF pausou áudio e manteve metrônomo em execução. Hino 96 — padrão OFF e MP3 independente. Seis regressões simuladas passaram novamente no HTML com SHA final. Escuta musical, dispositivos móveis e conferência de outros controles ainda pendentes.
- Pages: 242 MP3 legados, 1.177.819.441 bytes, mantidos no Git. `_config.yml` (commit 67b5a30) exclui somente `audio/` da publicação Jekyll. Motor ativo utiliza R2; API de auditoria permanece acessível; versões arquivadas com links diretos legados não devem depender de URLs Pages /audio/. Estimativa do restante bruto 176.396.900 bytes. Confirmar artefato e site publicados pós-build.
- Próxima etapa: validar visualmente a correção em desktop/celular, escutar metrônomo e MP3, testar navegação/partitura, coros e independência do áudio; solicitar aprovação explícita antes de promover V2.1. Não alterar MP3, SW, assets ou backups nesta etapa.

## 08/12/2026 — Continuidade do index
Atualizado STATUS e avisos de retomada. Publicação relatada pelo usuário; verificação independente pendente. Nenhum HTML alterado.

## Atualização de continuidade — 03/12/2026 — V7.81.69 / próxima V7.81.70 (TESTE)

- Base técnica: `teste-multimidia.html` V7.81.69; produção `index.html`, backup `indexUV.html`, SW e dados já existentes protegidos. Não promover produção sem autorização e validação.
- Acervo de partituras no GitHub conferido até 360 (459 arquivos); a presença de arquivos não implica aprovação musical integral. Próxima carga 361–370, aditiva, sem editar os hinos 1–120, nem regredir os demais, coros, favoritos, registros, relatórios, PWA, SEO e Analytics.
- O usuário confirmou em 03/12/2026 que os MP3 das próximas cargas já estão construídos e hospedados em Cloudflare R2. **Não gerar novamente MP3**; verificar disponibilidade individual, BPM-base real de gravação e vínculo com metrônomo. Padrão encontrado no código: `https://pub-7199add30ab64a9dbb3534ca0f86ae57.r2.dev/audio/hino-N.mp3`. Revisão pontual do Hino 360 permanece pendente.
- Fonte original recuperada: https://github.com/eneiasramos/ccb-hinario-5-do, `do/musescore/xml/hino-N.mscx`. Os 10 MSCX 361–370 foram lidos. Usar fonte original para letra, estrofes/coro/final, páginas JPG e dados musicais. Conferir direitos/permissões e não inventar valores. BPM inicial conforme padrão musical aprovado, acima da média quando adequado, dentro da faixa; figura de pulso e BPM-base de áudio não são intercambiáveis. Preservar controles +/−, volume/mute, play/pausa/parar, sincronismo e layout atual.
- YouTube instrumental: Orquestra Sacra prioritária, Orquestra Paulista, Orquestra Hymns, Antony Andrey quando autorizado e instrumental; Spotify: Orquestra Sacra prioritária e alternativas já autorizadas; YouTube Music: Vozes do Campo — Hinos CCB. Somente gravação individual verificada ou recorte definido autorizado; sem busca genérica, sem nome de canal no botão, indisponível quando não confirmado.
- Auditorias reportadas pelo usuário: 74/76 corrigidos e aprovados; 142 e amostras 321/326/332/340/351 aprovadas; 360 com ressalva auditiva. Não equivale a aprovação dos 360 individualmente.
- Estado desta atualização: documentação e inventário, não implementação da V7.81.70. Nenhum HTML/MP3/partitura publicado ou modificado por esta atualização. Os registros históricos abaixo permanecem como referência datada.

---

## REV11.7 — 14/11/2026 — V7.81.16 TESTE: cabeçalho musical organizado
- Aplicado o layout aprovado: **Tonalidade** ao lado de **Andamento** no cabeçalho do metrônomo, com indicação clara do BPM já cadastrado para cada hino e unidade de pulsação preservada (♩, ♪, ♩., 𝅗𝅥).
- Hino 74 inicia em **84 BPM**, slider 72–88, reset/Padrão 84; MP3 de referência V3 em 83 BPM continua com ajuste de velocidade opcional `playbackRate=BPM/83`.
- Mantidos controles BPM/pulso/volume e a opção de sincronização *dentro* do metrônomo, sem painel informativo duplicado.
- Mudança restrita à apresentação: um CSS, um script e comentário aditivos; todos os dados musicais e recursos anteriores preservados. **35 scripts JS sem erros**, tela testada em 320/390px e vários tamanhos desktop, sem overflow do cabeçalho.
- A nova versão é **HTML local para testes**; reprodução real HTTPS continua pendente. `index.html` e `sw.js` de produção não alterados. [Regras REV11.7](LAYOUT_TONALIDADE_ANDAMENTO_REV11_7.md).

---

## REV11.6 — 14/11/2026 — V7.81.15 TESTE: início e Padrão em 84 BPM
- A V7.81.14 recalculava o padrão como ponto médio matemático 80 BPM. O usuário definiu expressamente o início do Hino 74 em **84 BPM**; corrigidos resumo, campo, slider e ação ↺ Padrão para este valor, mantendo faixa 72–88.
- **80 é a média matemática, 84 é a preferência de estudo acima da média**, não uma nova média calculada.
- Ao mover o slider, indicador de velocidade/BPM atualiza mesmo antes da abertura do áudio. MP3 V3 físico de 83 BPM não alterado; taxa de reprodução quando vinculado começa em 84/83.
- 34 scripts válidos; Chromium confirmou 84 inicial, 84 após reset e 88 após slider. Dados de 1–210/Coros, fontes musicais, outros BPM e layout intocados.
- Alteração preparada somente no HTML de TESTE; não publica `index.html` nem substitui `teste-multimidia.html` no GitHub. [REV11.6](HINO74_BPM_INICIAL_84_REV11_6.md).

---

## REV11.5 — 14/11/2026 — Hino 74 Orquestra V3 / V7.81.13 TESTE
- Usuário relatou que a V2 ainda apresentava corte/reataque na fermata e precisava de mais graves, e esclareceu que andamento deve ser **um pouco acima da média**, não necessariamente o máximo.
- Refiz **Hino 74 diretamente do MSCX**, ♩=**83 BPM** dentro de 72–88 (média 80), dividindo corretamente 1ª/2ª terminações (fermatas) e 3ª terminação/Final. A semibreve é sustentada sem edição de trechos de MP3: ~3,68s de arco contínuo e ~0,15s de respiro antes da nova estrofe. Tuba, contrabaixo e naipes graves reforçados.
- Novo áudio 44,1kHz estéreo 256kbps, 166,37s, RMS ≈−17dBFS e pico ≈−3,9dBFS, sem saturação digital detectada. TimGM6mb continua síntese General MIDI; confirmação auditiva pendente.
- **Teste V7.81.13** modifica só BPM do metrônomo 74 (84→83) nos objetos de mídia e implementa checkbox **MP3 acompanha BPM**, piloto somente 74. `playbackRate=BPM/83` com preservação de altura conforme navegador; desativação devolve velocidade original do player.
- **Não confundir ligação de velocidade com fase exata dos cliques**. Nenhuma mudança em outros hinos, letras, mídias, partituras, controls/volume, `index.html` ou `sw.js`.
- Teste Chromium em memória validou BPM77/83/85 e checkbox, sem JS errors; 34 scripts válidos. Reprodução real no HTTPS e aprovação musical ainda pendentes. [REV11.5](HINO74_ORQUESTRA_SINCRONIA_REV11_5.md).

---

## REV11.4 — 14/11/2026 — Hino 74 V2 a ♩ = 84 BPM (TESTE)
- A indicação verdadeira da partitura MSCX é **♩ = 72–88 BPM**; a V1 usou 72, extremo mínimo, contrariando a preferência musical já definida de **andamentos na metade superior da faixa**. A V2 adota **84 BPM**.
- Preservadas as duas fermatas expressivas, mais curtas (aprox. 3,57 s) e as demais notas/timbres por ajuste de tempo sem transposição. MP3 teste 164,08 s, comparado com V1 191,43 s.
- Preparado HTML V7.81.12 TESTE mudando somente `metronomo.bpm` do Hino 74 de 80 para 84, sem alterar outros hinos, letras, mídias ou layout; 33 scripts válidos. Áudio e HTML ainda exigem aprovação auditiva; não publicados em produção.
- **Regra permanente:** para cada hino, respeitar a unidade de pulso e escolher tempo entre a média e a máxima da faixa impressa, nunca o mínimo automaticamente. Ver [REV11.4](ANDAMENTO_HINO_74_REV11_4.md).

---

## REV11.3 — 13/11/2026 — V7.81.11 TESTE: modos entre modais e sequência circular
- Corrigido `getNext`: após Hino 210, **Próximo abre o Hino 1**, respeitando a mesma mídia; Anterior no Hino 1 retorna ao 210. Coros também contornam fim/início.
- **Repetir** reinicia a mesma mídia no mesmo modal; **Aleatório** escolhe outro hino elegível; **Parar** não navega. O controlador preserva a plataforma e o volume.
- Hino **21** (`partitura-especial`) não exige tocar o MP3 inteiro por estrofe antes de avançar.
- YouTube/YTM obedecem ao término sinalizado pela API e ao fim de trecho de coletânea, com ressalva de bloqueios de autoplay. Spotify: anterior/próximo manuais, sequência automática não garantida no iframe atual.
- **Validação:** 23/23 testes de navegação e 10/10 testes YT/YTM com API simulada; Hino 21 testado, 33 scripts válidos, sem erros JS. Testes de plataformas reais ainda pendentes.
- **Mudanças restritas a 2 scripts**; nenhum dado musical, CSS, partitura, MP3, metrônomo, favorito, registro, mídia externa, `index.html` ou `sw.js` alterado. Versão local de TESTE ainda não homologada. [Detalhes REV11.3](SEQUENCIA_ENTRE_MODAIS_REV11_3.md).

---

## REV11.2 — 13/11/2026 — V7.81.10 TESTE: corrigir rolagem do modal desktop
- Identificada regressão na V7.81.9: `overflow-y:auto` no desktop permitia rolagem interna, deslocando botões e ocultando parte da partitura. Havia espaço horizontal suficiente para melhorar a distribuição.
- **CSS aditivo somente**: modal de mídias até 1450px no desktop, duas colunas mais largas, Ocasiões/Apropriação lado a lado, painel de metrônomo e partitura preservados, rolagem do MP3 eliminada; celular e vídeo flutuante intocados.
- **Teste com MP3/partitura reais em Chromium:** 1027×392 caiu de 80px de conteúdo rolável para zero; 1024×500, 1280×590, 1280×720 e 1600×900 sem rolagem no MP3; mobile 390×844 idêntico na geometria.
- **33 scripts válidos e arquivo HTML V7.81.9 original idêntico byte a byte após retirar o novo CSS.** Nenhum hino 1–210, coro, MP3, partitura, letra, fonte, metrônomo, botão, registro, favorito ou produção alterado.
- V7.81.10 entregue **somente como pacote de TESTE**, sem upload do HTML no GitHub; validar no Windows/Android e zoom 125%/150% antes de aprovação. [Documento REV11.2](MODAL_DESKTOP_SEM_ROLAGEM_REV11_2.md).

---

## REV11.1 — 13/11/2026 — V7.81.9 TESTE: botões de mídia 201–210 sem links de pesquisa
- A V7.81.8 apresentava pesquisas e subtítulos de canais nos botões; V7.81.9 mantém somente as marcas **Spotify, YouTube e YouTube Music**.
- Removidos links de buscas e canais genéricos em 201–210; botões sem faixa adequada permanecem **desabilitados** em vez de associar música errada.
- Incluídos 6 vídeos instrumentais das fontes aprovadas (201, 204, 205, 207, 208, 209), 3 IDs individuais do Spotify Orquestra Sacra (205, 206, 208; os dois primeiros obtidos de catálogo de terceiros) e 2 trechos de coletânea do Vozes do Campo (201/210) **ainda não confirmados auditivamente como canto**. Cobertura 11 de 30 opções, 19 permanecem pendentes.
- Confirmado em Chromium 390px nos modais 201/202/205/207/208/209/210; 33 scripts sintaticamente válidos; 210 hinos, seis coros e dados 1–200 preservados. MP3, partituras, controles em linha única e volume inalterados.
- HTML V7.81.9 preparado para teste, **não promovido a produção**. [Relatório REV11.1](CORRECAO_MIDIAS_201_A_210_REV11_1.md).

---

## REV11 — 13/11/2026 — V7.81.8 TESTE: Hinos 201–210 / Orquestra V4.5
- Extensão aditiva do `teste-multimidia` V7.81.7 com dez novos hinos, letras/coros, partituras JPG, metrônomos e 10 MP3 `audio/hino-201.mp3`…`audio/hino-210.mp3`, renderizados das fontes MSCX.
- Instrumentação orquestral V4.5 sintética TimGM6mb, soprano em cordas, tenor e graves reforçados, ligaduras/fermatas; BPM individual perto do máximo, conforme score. Hinos 205 (♩. = 54, áudio ♩ = 81), 206 (♪ = 134, áudio ♩ = 67) e 208 (𝅗𝅥 = 53, áudio ♩ = 106) exigem unidade de pulso distinta.
- Dez imagens de partitura, incluindo recorte exclusivo Hino 201 da folha compartilhada 200–201.
- YouTube 209 Orquestra Sacra Paulista individual; Spotify 208 Orquestra Sacra Paulista identificado em catálogo. Demais fontes 201–210 ficam como buscas rotuladas/pendentes, não gravações inventadas. Política de identidade REV10.3.1 intacta.
- **Integridade:** `MULTIMIDIA` e `LETRAS` 1–200 / 6 Coros idênticos à V7.81.7; 33 scripts válidos, modal 210 aberto em 390/1280 px sem JS error. Testes de reprodução real/qualidade auditiva ainda pendentes.
- Repositório verificado antes da entrega: `index.html` e `teste-multimidia.html` ambos V7.81.7, blob `75e029955ec02787253ea6453849cf8712d45c8e`. **Nenhum HTML remoto, MP3 remoto ou produção foi alterado por esta entrega.**
- Documentação completa: [CARGA_HINOS_201_A_210_REV11.md](CARGA_HINOS_201_A_210_REV11.md).

---

## REV10.9 — 13/11/2026 — V7.81.7 TESTE: controles à mostra
- O usuário rejeitou o expansor "Sequência" da V7.81.6 com botões distribuídos em duas linhas. V7.81.7 exibe **dez botões em uma única faixa compacta**, sem necessidade de expandir.
- Preservados transportes, quatro modos ao terminar, minimizar e fechar somente mídia, ícones monocromáticos, player MP3 nativo, mute reversível e masterização +4,3 dB já gerada.
- Alteração cirúrgica somente do markup/listener do expansor e CSS específico de visibilidade. Não altera dados de hinos 1–200, Coros 1–6, links, partituras, MP3, letras, registros e produção.
- Chromium: **320/390/768/1280 px**, dez botões em uma linha, sem overflow e sem erros JS. 33 scripts válidos; simulação de mute preservou 37% na transição Hino 199→200. Execução real em HTTPS ainda pendente.
- HTML V7.81.7 entregue em pacote para TESTES, **não** promovido a produção. Ver [norma REV10.9](BOTOES_VISIVEIS_REV10_9.md).

---

## REV10.8 — 13/11/2026 — V7.81.6 TESTE (player nativo e ganho)
- A pedido do usuário, removidos botões próprios `Vol.`, `⋮` e seus painéis. MP3 utiliza **apenas a barra nativa** (play/pausa, posição, alto-falante e opções conforme navegador).
- Reduzido espaço visual: comandos anteriores/próximos, modos de término, minimizar e fechar foram **mantidos**, porém barra de sequência fica **recolhida até tocar Sequência**; Minimizar e Fechar continuam visíveis.
- Mute e volume persistente corrigidos inclusive para alterações rápidas (32% → mute → próximo hino → desmute volta a 32%). Velocidade nativa pode persistir por `ratechange`.
- Masterizados MP3 **191–200**, novo lote somente de TESTE, **+4,3 dB**, picos −2,7 a −1,1 dBFS; preservar versões V4.4 e não tocar MP3 1–190. **É necessário enviar esses 10 arquivos** para a melhoria sonora ser ouvida.
- Conferências: objetos `MULTIMIDIA` e `LETRAS` idênticos à V7.81.5; **33 scripts JS válidos**; Chromium 390px abriu modal, confirmou player nativo e sequência recolhida, manteve mute 199→200, sem erros. **Reprodução de áudio real não verificada** no browser isolado.
- Nenhum `index.html` de produção nem `sw.js` modificado; V7.81.6 é pacote local para testes e não implica publicação. [Norma REV10.8](PLAYER_NATIVO_MASTERIZACAO_REV10_8.md).

---

## REV10.7 — 13/11/2026 — V7.81.5 TESTE: controles MP3 e mute
- Corrigidas quatro pendências reportadas com imagens: (1) removida tarja informativa redundante sob MP3, mantendo alerta de arquivo ausente; (2) criado botão **⋮ próprio do Guia**, com velocidade 0,75×/1×/1,25×/1,5×/2× e **Baixar MP3**; (3) mute não apaga último nível audível, e é reversível após navegação, incluindo botão `Vol. → Ativar som`; (4) ocultada no botão YouTube a legenda interna “Fonte enviada pelo usuário”.
- Velocidade MP3 preservada entre hinos, preferencialmente por `localStorage`. Último volume audível registrado separadamente do estado silenciado, evitando que o áudio seguinte permaneça em 0 após desmutar.
- Sem alterações nos metadados dos Hinos 1–200/Coros, nas letras, links musicais, MP3 V4.4, partituras, registros/favoritos, controles de sequência ou metrônomo.
- **Validação técnica:** 33 scripts sem erro de sintaxe, dados estáticos preservados e **17 de 17** testes em navegador isolado aprovados. Execução real do HTML integral e testes em celular/desktop continuam pendentes; não confundir testes isolados com aprovação funcional.
- Gerada apenas **V7.81.5 para TESTE**. `index.html` e `sw.js` protegidos; HTML remoto de testes deve ser conferido antes de substituir. [Detalhes REV10.7](MELHORIAS_PLAYER_MP3_REV10_7.md).

---

## REV10.6 — 13/11/2026 — V7.81.4 TESTE: mapeamento de vídeos fornecido pelo usuário
- Integrados ao arquivo **local de testes V7.81.4** os vídeos informados para 192 (`qlDVRkAZvAM`), 193 (`kzKgpHuYboU`), 194 (`DmQEpuRVPCg`), 196 (`WaGmOAuiYxg`), 197 (`A12O86QYxt4`), 198 (`4W8dPu7NM7k`) e 199 (`kEbHExWm-Sk`). Hino 200 manteve `OgNlZz43BEw`; 191 e 195 foram preservados.
- Hino **199 tem segundo candidato** `8GDPODmDoTk`, registrado para comparação **sem sobrescrever a opção principal**.
- Links canônicos `watch?v=ID` sem parâmetros `list=RD...` ou `start_radio=1`, preservando a sequência sob controle do Guia.
- **Associação por número informada pelo usuário; autoria do canal e execução instrumental ainda pendentes de auditoria audiovisual.** Não marcar fontes como aprovadas apenas pela existência do URL.
- 200 hinos, 6 coros, 33 scripts válidos; MP3, partituras, letras, Spotify, YouTube Music, controles e volume inalterados; ZIPs testados. O navegador automatizado não completou a reprodução de todos os vídeos.
- **Somente arquivos de teste e documentação.** Nenhuma mudança no `index.html` de produção. [Inventário REV10.6](LINKS_YOUTUBE_191_A_200_REV10_6.md).

---

## REV10.5 — 13/11/2026 — Nove URLs fornecidas para conferência (documentação, NÃO integração)
- Recebidos 9 IDs de vídeo YouTube para suprir mídias 191–200, listados em [LINKS_RECEBIDOS_191_200_REV10_5.md](LINKS_RECEBIDOS_191_200_REV10_5.md).
- `OgNlZz43BEw` já estava associado ao Hino 200 na V7.81.3. Os outros 8 IDs não puderam ser auditados quanto a número/título/canal e caráter instrumental ou vocal devido à indisponibilidade da consulta de metadados do YouTube neste ambiente.
- Retirados os parâmetros de Rádio (`list=RD...`, `start_radio=1`) **no registro de URLs canônicas**, para não confundir vídeos seguintes com hinos do Guia; nenhum link foi atribuído ao hino errado apenas para preencher o botão.
- **Não houve alteração no HTML de testes nem em `index.html` por esta anotação.** Curadoria REV10.4 permanece pendente de aprovação dos IDs.

---

## REV10.4 — 13/11/2026 — V7.81.3 TESTE: fontes 191–200 conforme política
- Corrigida a curadoria dos Hinos 191–200 no **HTML de teste entregue separadamente**, preservando o código de player/volume da V7.81.2 e todos os MP3 V4.4, letras, partituras, 1–190 e Coros.
- **YouTube instrumental**: 4 vídeos das fontes permitidas (191 Orquestra Sacra, 194 Orquestra Hymns, 195 e 200 Orquestra Sacra), 6 buscas explícitas em fontes autorizadas. Não reutilizar gravações cantadas nem artistas não aprovados.
- **Spotify**: 3 faixas individuais de fonte autorizada (191 Antony Andrey, 193 e 199 Orquestra Sacra) e 7 pesquisas rotuladas, não faixas falsas.
- **YouTube Music cantado**: 4 coletâneas candidatas Vozes do Campo (191, 193, 199, 200) com intervalo marcado e **confirmação auditiva de canto pendente**; 6 sem link vocal comprovado. Removido o uso indiscriminado de vídeo instrumental do YouTube.
- Excluídos IDs anteriores de artistas não autorizados. Conformidade numérica **Hinário nº 5 + número + título**; não confundir volume do álbum com hino.
- 200 hinos, 6 coros e 33 scripts válidos. Preservação dos dados e letras anteriores verificada. Testes reais das plataformas e do volume/autoplay externos ainda pendentes.
- **V7.81.3 é teste incompleto para validação**, não publicação em produção. GitHub recebeu documentação REV10.4, **não o HTML**. Ver [mapa e pendências](CURADORIA_MIDIAS_191_200_REV10_4.md).

---

## REV10.3.1 — 13/11/2026 — Esclarecimento de fontes (somente documentação)
- **YouTube:** instrumental/orquestral; somente Orquestra Sacra, Orquestra Paulista, Orquestra Hymns, Antony Andrey.
- **YouTube Music:** cantado/vocal, com **Vozes do Campo — Hinos CCB como fonte expressamente prioritária**; alternativas somente as vozes já autorizadas.
- **Spotify:** Orquestra Sacra prioritária; demais fontes somente se previamente autorizadas.
- Reafirmada proibição de intérpretes extras para completar botões e confusão de volume/álbum com número de hino.
- **Não houve alteração de HTML, MP3 ou dados de produção** nesta ratificação. Os links externos dos Hinos 191–200 na versão de teste ainda precisam ser revisados.

---

## REV10.3 — 13/11/2026 — Política de identidade multimídia (somente DOCUMENTAÇÃO)
- Formalizada a regra permanente do usuário: **YouTube = instrumental orquestral** somente de **Orquestra Sacra, Orquestra Paulista, Orquestra Hymns e Antony Andrey**; **YouTube Music = cantado/vocal** de fontes CCB já indicadas; Spotify prioriza Orquestra Sacra e apenas alternativas musicais autorizadas.
- **Não** adicionar intérpretes externos à lista aprovada nem reutilizar vídeos instrumentais do YouTube para preencher YouTube Music. Metadados corretos de número/título não bastam se a mídia tiver caráter musical errado.
- Auditoria obrigatória: número **e** título do Hinário nº 5, edição, artista e modo vocal/instrumental. Número do **volume** de álbum, ordem da faixa ou Hinário nº 4 não é número do hino.
- O inventário de mídia 191–200 da **REV10.1** contém fontes não aprovadas (ex.: Spotify O Canto dos Fiéis/DioCarv/Douglas Alves/Gustavo Bueno/Encontro dos Amigos; YouTube Hino 194 Orquestra Expressiff) e vídeo do YouTube reutilizado em YouTube Music sem prova de canto. Esses links são **pendências de adequação** e **não devem ser tratados como aprovação**.
- REV10.3 **atualiza os documentos GitHub**, não o `teste-multimidia.html` nem `index.html`; corrigir as mídias em uma nova V7.81.x de TESTE com fontes auditadas. Permanecem válidas as regras de controles, sequência e volume da REV10.2.
- Documento canônico: [POLITICA_FONTES_MULTIMIDIA_REV10_3.md](POLITICA_FONTES_MULTIMIDIA_REV10_3.md).

---

## REV10.2 — 13/11/2026 — V7.81.2 Controles e volume (TESTE)
- Próximo/Anterior imediatos; Parar/Próximo/Repetir/Aleatório ao término; modos preservados ao mudar de hino.
- **Correção:** MP3 integral `modoReproducao='partitura'` deve tocar uma única vez, independentemente da quantidade de estrofes. Isso evita repetir a gravação inteira antes de avançar.
- Volume de MP3 persistido a partir do slider nativo ou popover `Vol.` (inicial 50%); compartilhado entre hinos e com players YouTube/YouTube Music por API, salvando preferência em `localStorage` quando disponível.
- YouTube/YTM: aplicar volume no player pronto, capturar mudanças nativas via consulta periódica, preservar último volume antes de navegar; autoplay depende das políticas do navegador.
- Spotify: Anterior/Próximo trocam a faixa e exigem toque em reproduzir no Spotify; controles automáticos, volume e término ficam desabilitados por não haver API confiável no iframe. **Não declarar continuidade automática no Spotify.**
- Testes: 12/12 no player isolado e 3/3 de volume YouTube com API simulada, sem erros JS. Dados 1–200 e Coros 1–6 preservados; scripts com sintaxe válida. Testes end-to-end em plataformas reais e mobile/desktop ainda pendentes.
- HTML V7.81.2 disponibilizado para upload **no ambiente de testes**. Nenhum `index.html`, `sw.js`, áudio ou partitura foi alterado. Ver [regras e checklist REV10.2](CONTROLES_REPRODUCAO_REV10_2.md).

---

## REV10.1 — 13/11/2026 — Correção V7.81.1: Spotify, YouTube e YouTube Music (testes)
- Foram pesquisadas as fontes prioritárias **Orquestra Sacra, Orquestra Sacra Paulista, Vozes do Campo CCB, Orquestra Hymns e Antony Andrey**, com utilização complementar de gravações individualmente conferidas pelo número/título do **Hinário nº 5**.
- **Ligações 191–200:** YouTube 10 vídeos individuais; Spotify 7 IDs de faixa individuais e 3 buscas direcionadas rotuladas **Pesquisar** (195, 196, 198); YouTube Music 2 coletâneas temporizadas (191 0–208 s e 200 253–483 s) e 8 vídeos compartilhados com YouTube — estes não são faixas independentes verificadas no catálogo YTM.
- **Regra obrigatória:** número de **volume/álbum**, posição sequencial em um álbum e numeração em outros hinários **não identificam o número do Hino no Hinário nº 5**. Cruzar número e título exatos, identificar intérprete e não apontar para faixa diferente ou álbum como se fosse áudio individual.
- V7.81.1 foi preparada **localmente**, acrescentando exclusivamente campos externos de `MULTIMIDIA` para 191–200; não altera MP3 Orquestra V4.4, letras, partituras, metronômicos ou layout, nem 1–190/Coros 1–6. Igualdade dos dados antigos e sintaxe dos 32 scripts verificadas.
- Sem teste funcional visual nem publicação do HTML no GitHub. **`index.html` e `sw.js` intocados; `teste-multimidia.html` remoto permanece V7.80**. Consulte [FONTES_EXTERNAS_191_A_200_REV10_1.md](FONTES_EXTERNAS_191_A_200_REV10_1.md) para IDs, artistas e estados. Não interpretar correção como aprovação final.



**Verificação final de publicação (13/11/2026):** o arquivo remoto `teste-multimidia.html` já corresponde exatamente à base local **V7.81**, SHA Git `b3df54ec10ea65853a298b8ca2d541ae11ef51a1`; ainda **não** contém os metadados novos da **V7.81.1**. Somente a documentação REV10.1 foi publicada nesta etapa; a produção `index.html` continua intacta. Nas notas anteriores, o status V7.80 refere-se a uma consulta anterior e está superado.

---

## REV10 — 13/11/2026 — HTML V7.81 e MP3 191–200 V4.4 (preparados para TESTES)

- **Base técnica:** `teste-multimidia.html` V7.80 verificada no GitHub; novo HTML **V7.81** gerado como extensão aditiva para Hinos 191–200. Nenhuma mudança nos objetos de letras e mídias dos Hinos 1–190 e dos Coros 1–6.
- **MP3:** dez arquivos `audio/hino-191.mp3` a `audio/hino-200.mp3` idênticos por SHA-256 à Orquestra V4.4 aprovada para integração no teste. Soprano mais próximo de cordas, tenor reforçado, tuba/contrabaixo mais perceptíveis, sustain e fermatas mais audíveis; conserva-se a limitação de timbre sintético TimGM6mb. Um MP3 por hino.
- **Partituras:** 12 JPG extraídos dos PDFs originais; Hinos 198 e 200 têm duas páginas, hino 191 foi recortado de PDF compartilhado. Não há mistura de pautas de outros hinos.
- **Letras e metrônomo:** três estrofes por hino, coros segundo a partitura; pulsação **♪** nos Hinos 191–193, **♩** nos Hinos 194–200, com faixas individuais e BPM equivalentes aos áudios aprovados.
- **Links externos:** Spotify, YouTube e YouTube Music para 191–200 NÃO foram inventados; integração pendente de URLs verificadas. Os vínculos anteriores (1–190) foram preservados.
- **Validações:** 200 chaves consecutivas em `MULTIMIDIA` e `LETRAS`; 1–190 e Coros 1–6 sem mudanças; 32 scripts executáveis com sintaxe válida; hashes dos 10 MP3 iguais aos V4.4. Navegador local bloqueado por política (`ERR_BLOCKED_BY_ADMINISTRATOR`): testes de tela em celular/desktop e execução online ainda pendentes.
- **Publicação:** nenhum `index.html`, `sw.js`, áudio 1–190, ou página de teste do GitHub foi substituído nesta entrega. **V7.81 permanece arquivo de teste para envio e avaliação**, não versão promovida a produção.
- **Próximo passo:** conferir 190→191, 198/200 multipágina, último Hino 200, controles/rolagem, MP3, registros/favoritos e links externos em dispositivo real; após aceite, emitir REV11/V7.82 para mudanças posteriores.

---

# Guia do Hinário nº 5 — Histórico de versões (curado)

**Atualizado:** 12/11/2026 — revisão documental REV09. Lista de marcos relevantes, não um changelog completo linha a linha. As versões intermediárias e detalhes devem ser confrontados com os respectivos arquivos de teste.

| Versão | Marco relevante | Estado / cuidado |
|---|---|---|
| V7.44–V7.46 | Estrutura de partituras, visualizador, zoom e navegação | Pilotos; produção não deve ser alterada automaticamente. |
| V7.48 | Leitura contínua de múltiplas páginas da partitura no celular | Preservar especialmente o Coro 5. |
| V7.49–V7.51 | Modos de sequência, mini-player MP3, vídeo flutuante e “Abrir na origem ↗” | Políticas externas podem limitar autoplay. |
| V7.56–V7.58 | Janela de vídeo agrupada/arrastável, anterior/próximo e minimizar | Evitar controles soltos e atraso ao arrastar. |
| V7.59–V7.61 | Reprodução/pausa/parar, fechar somente mídia, controles vetoriais compactos | Uma linha, identidade navy/off-white. |
| V7.62–V7.65 | Distribuição responsiva no desktop e preservação dos rótulos de botões ativos | Evitar corte do título e rolagem. |
| V7.66–V7.70 | Registros compactos, rótulo “Registros”, notificação, separador com clave | Não empurrar mídias para baixo. |
| V7.71–V7.72 | Tentativas de ajustes que provocaram regressões visuais | **V7.72 descartada; não usar como base**. |
| V7.73 | Correção isolada do metrônomo em desktop de pouca altura | Base estável retomada a partir da V7.70. |
| V7.74 | Proporção de botões, badge, clave e setas sem sobreposição | Preservar resultados nos Hinos 1/103/160. |
| V7.75 | Corrige filtro individual persistindo na lista geral de Hinos chamados | Caso Hino 44. |
| V7.76 | Hino 61: MP3 linear corrigido com referência `?v=776` | **Áudio do HTML é linear, NÃO a orquestra V2**. |
| Orquestra Hino 61 V2 | Timbres encorpados e fermatas moderadas, aprovada auditivamente | **Preservada como mix histórica e referência do MIDI**. |
| Orquestra Hino 61 V3 — Tuba Grave | Mixagem com baixo reforçado e harmonia mais contrastante; **aprovada pelo usuário em 12/11/2026** | **Nova referência orquestral**, arquivo separado; não integrada ao HTML/produção. |

## Política de versões

Cada entrega aprovada deve adicionar: data, número **novo**, objetivo, arquivos alterados, impacto nos hinos, teste visual/funcional, limitações conhecidas e a confirmação de que `index.html` permaneceu intocado (ou foi promovido após autorização). Separar versões **experimentais**, **aprovadas** e **publicadas**.

## Revisões do dossiê (independentes das versões do Guia)

| Revisão | Data | Aprovação incorporada | Código/mídia alterados? |
|---|---|---|---|
| **REV02** | 12/11/2026 | Documentação sincronizada a cada aprovação; Hino 61 V2 vira referência inicial. | **Não.** HTML de teste permanece V7.76. |
| **REV03** | 12/11/2026 | Usuário aprovou Hino 61 **Orquestra V3 — Tuba Grave**: reforço de graves mais equilibrado; V3 substitui V2 como referência sonora para novas cargas. | **Somente pacote documental e áudio V3 adicionado.** Nenhuma edição no HTML ou produção. |

**Regra para lançamentos seguintes:** registrar sempre o novo marco nos arquivos de continuidade, distinguir as versões musical/web e distribuir um pacote documentado no mesmo ciclo da aprovação. Nunca renomear um experimento como versão aprovada sem verificação e aceite.

## REV04 — 12/11/2026
- **Hino 61 V4.1 aprovado:** ligaduras revisadas, acústica natural V4, grave V3. Substitui V3 como referência de timbre, preservada para backup.
- **Padrão definitivo:** apenas `audio/hino-N.mp3`; não expandir `audio/orquestral/`, nem oferecer seletor de áudio duplicado.
- **HTML V7.77 preparado:** cache-bust do MP3 Hino 61 `?v=777`; nenhuma outra funcionalidade/estilo modificado.
- Próximas cargas: Hinos 161+, coros, letras/partituras e mídias; preservar 1–160 fora de correções autorizadas.
- Produção `index.html` preservada; a troca do arquivo MP3 em `audio/` afeta o site público que já utiliza esse endereço.

## REV05 — 12/11/2026 — MP3 161–170
- Usuário aprovou a primeira geração dos dez MP3 dos Hinos 161–170, já disponíveis como pacote local de teste.
- **Andamento para futuras cargas:** ligeiramente mais vivo, quando musicalmente adequado e compatível com a partitura; respeitar caráter, ligaduras e fermatas.
- Os dez MP3 ainda **não estavam** na pasta `audio/` do GitHub nesta verificação. Publicação e integração ao HTML continuam como próximos passos distintos.
- Manter um MP3 em `audio/hino-N.mp3`, preservar hinos 1–160, `index.html` e sem novo botão de orquestral no modal.


## REV06 — 12/11/2026 — Correções V7.78.2 (não aprovada/publicada)
- Hino 162: etiqueta `Final` no lugar de `Coro`, conforme a partitura e a 3ª terminação; conteúdo preservado.
- Navegação modal após 160: retirado segundo limite fixo, distinto da sequência automática V7.78.1.
- Instrumental MP3: botão compacto `Vol.` com slider popover, sem nova linha ou rolagem horizontal.
- Regras futuras: revisar `rall.`, `poco rall.`, tercinas, ligaduras e fermatas para cada novo MP3; andamento mais vivo apenas quando adequado.
- Confirmada no repositório a publicação dos dez MP3 e das dez partituras 161–170.
- Testes locais: JS sintaxe OK, Chrome 320/390/1280, Hino 162 Final, navegação, slider; aguardando aprovação no dispositivo real.


## REV07 — 12/11/2026
- **V7.78.3 aplicada** no repositório de testes conforme confirmação do usuário: reflow consistente com metrônomo + mídia, independentemente da ordem de abertura. Continuar observando eventuais falhas em dispositivo real.
- MP3 171–180 **gerados e validados tecnicamente, pendentes de aprovação auditiva e upload**. +4,5% de andamento como proposta experimental para uma execução um pouco mais viva.
- Ligaduras de prolongamento nos Hinos 171/177; fermatas no 171/172/174/179/180 tratadas discretamente. Conferir musicalmente e não assumir ausência de tercinas/rall. sem inspeção visual.
- `index.html` de produção e Hinos 1–170 preservados. A próxima integração ao HTML de testes depende da aprovação musical do lote.

## REV08 — 12/11/2026 — Lote musical V3.1 para avaliação
- Aprovada a direção sonora das amostras 171/177 V3.1; construída a carga completa MP3 171–180 usando a mesma instrumentação virtual.
- Preservados sem recodificação os MP3 171 e 177 da V3.1; novos MP3 172–176,178–180 produzidos para avaliação musical.
- Vibrato sutil, soprano médio, tenor/baixo presentes e andamento da carga anterior mantido.
- Som produzido com TimGM6mb; Sonatina não instalada. Arquivos ZIP preparados, mas MP3 **não enviados ao GitHub**, sem integração ao HTML nem promoção a produção.

## REV09 — 12/11/2026 — Base V7.79 preparada para TESTES
- MP3 V3.1 171–180 mantidos sem refação. Para o lote seguinte: sustain natural, sem oscilação de volume.
- HTML de teste V7.79 construído com letras/coros, MP3, metrônomo, 12 partituras JPG e YouTube Music por capítulos.
- Hinos 171 e 177 possuem duas páginas; 172 e 178 foram recortados corretamente dos PDFs compartilhados; Hino 172 sem coro.
- Vínculos individuais Spotify/YouTube ainda não verificados; não inventar URLs.
- Sintaxe e testes locais Chromium em 320/390/1280/1536px concluídos. GitHub teste e produção não alterados nesta entrega, aguardando upload e aprovação.

**Correção de estado (REV09):** os 10 MP3 171–180 V3.1 já estavam publicados no GitHub, hashes exatos 10/10. Somente HTML de teste V7.79 e 12 JPG de partituras permanecem pendentes, sem mudança na produção.


## 10/12/2026 — Otimização da publicação (proposta PR #1)
- Base main: 5ea1b72d736bcaa25b1e301c2e49df3f8284877d; index.html SHA 4e23f207043d296c937f580b1ea39a9335c4f905; teste-multimidia.html SHA 45af1c012abca092b310a394ebe16f469eec0350. HTML e mídias originais não alterados.
- Inventário: 1.346.595.589 bytes em arquivos; audio/ 1.177.819.443 bytes. Proposta: 238 duplicatas fora do pacote somente se R2 confirmado; estimativa 184.729.423 bytes. Preservar 74/76 e variantes locais, partituras, backup e documentação. Nenhuma exclusão do Git.
- CI da PR verifica R2 por requisição parcial, referências locais e integridade dos HTML/JS; trava publicação acima de 850 MB. Resultados ainda não confirmados; teste musical e de navegador pendente.
- Após CI aprovado, revisar PR e configurar Settings > Pages > Source > GitHub Actions; publicação não ativada nesta etapa. Não promover teste para produção.
