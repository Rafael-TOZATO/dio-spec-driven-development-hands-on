# Spec — segundo jogo sem duplicação do motor

## Objetivo

Adicionar suporte demonstrável a Sonic the Hedgehog 2 ao Game Copilot, preservando Super Mario World e reutilizando contratos, profiler, transporte MQTT, knowledge-loader e ProgressionAdvisor.

## Decisões

1. Jogo escolhido: Sonic the Hedgehog 2.
2. Slug da wiki: `sonic-the-hedgehog-2`.
3. A telemetria utiliza os tópicos já existentes: `area_entered`, `level_started`, `level_completed`, `inventory_opened` e `boss_engaged`.
4. Perfis continuam sendo `casual`, `completionist` e `speedrunner`; as regras de inferência não são específicas de jogo.
5. O KnowledgeIndex é carregado a partir de `GAME_SLUG`; o motor gera referências de evidência usando `index.game`.
6. A primeira fatia da wiki cobre Emerald Hill Zone e Chemical Plant Zone, com dois atos por zona e os encontros de chefe identificados.
7. A demo recebe `game=` e `fita=`; o caminho padrão de Super Mario World permanece compatível.

## Não objetivos

- Captura de tela ou integração com emulador.
- Novos tópicos MQTT exclusivos de Sonic.
- Implementação de todos os níveis, rotas, Chaos Emeralds ou estados de personagem.
- Duplicação de PlayerProfiler ou ProgressionAdvisor.
- LLM no motor determinístico.

## Critérios de aceite

- Ambas as wikis são carregadas pelo mesmo knowledge-loader.
- O ProgressionAdvisor gera recomendação e evidência para o slug selecionado.
- A fita Sonic pode ser executada pela mesma demo.
- A documentação descreve o jogo, decisões, limites e execução.
- `npm test`, `npm run typecheck` e `npm run check:wiki` passam.

## Tickets planejados

O repositório upstream desabilitou GitHub Issues, retornando HTTP 410. Por isso, o ciclo foi documentado aqui e consolidado em um PR rastreável, sem afirmar que Issues foram criadas.

- T1 — abstrair seleção do KnowledgeIndex pelo slug do jogo.
- T2 — adicionar schema, mapa e entidades de Sonic 2.
- T3 — adicionar seletor de jogo e fita da demo.
- T4 — testar carregamento e evidência multi-jogo; atualizar documentação.
