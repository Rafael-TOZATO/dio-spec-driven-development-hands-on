# ADR-0003 — seleção de múltiplos jogos por KnowledgeIndex

- **Status**: Aceita no fork para a evolução Sonic 2.
- **Contexto**: O desafio pede um segundo jogo funcionando ao lado de Super Mario World, sem duplicar o motor de regras.
- **Decisão**: Cada jogo mantém uma pasta OpenWiki com schema e entidades. A aplicação carrega um único `KnowledgeIndex` por execução, selecionado por `GAME_SLUG`. O ProgressionAdvisor utiliza `index.game` para produzir referências de evidência específicas. A demo recebe `game=<slug>` e usa a fita correspondente.
- **Consequências**: O contrato de eventos, o PlayerProfiler, o EventBus MQTT e o ProgressionAdvisor permanecem compartilhados. IDs de área passam a ser strings, pois pertencem ao domínio de cada jogo.
- **Limites**: A primeira base Sonic 2 cobre somente Emerald Hill Zone e Chemical Plant Zone. Não cobre o jogo completo, captura de tela, integração com emulador ou telemetria específica do hardware.
- **Validação**: O teste multi-jogo verifica o carregamento da wiki, o objetivo inicial e a referência de evidência. A CI do PR executa typecheck, Vitest e check-wiki.
