# Regras permanentes do Guia do Hinário nº 5
Leia primeiro docs/STATUS.md e confira os arquivos reais e commits no GitHub. Consulte docs/DOCUMENTACAO_CONTINUIDADE.md, docs/CHECKLIST_VALIDACAO.md e docs/CHANGELOG.md como referências históricas; estados datados não substituem o código atual.
- Nunca reconstruir o Guia do zero. Alterações cirúrgicas em teste-multimidia.html primeiro.
- Proteger TODOS os hinos e coros existentes, inclusive novas cargas, IDs, letras, estrutura, mídias, partituras, BPM e funcionalidades. Correções específicas somente com autorização e diff.
- Preservar favoritos, registros, armazenamento local, relatórios, compartilhamento, PWA, SEO, Analytics e layout. Não alterar indexUV.html, sw.js ou assets compartilhados sem avaliar impacto e autorização.
- Produção index.html somente após autorização expressa e validação. SEO de produção: título sem Teste, robots e googlebot index,follow, canonical da raiz. Teste: noindex,follow.
- Não inventar dados musicais, links, testes ou aprovações. Distinguir teste, aprovado, integrado e publicado. Não gerar MP3 já existentes no R2.
- Antes de editar: conferir SHA, versão e escopo. Depois: diff, testes de regressão, atualizar STATUS e changelog. Se não conseguir ler a base integral ou validar, informar e interromper publicação.
- Aprovação musical exige escuta e conferência de partitura; testes estáticos não substituem isso.
