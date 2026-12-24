# Entrega DIO — Game Copilot

## Projeto publicado

- Aplicação: https://game-copilot-slides.vercel.app
- Repositório: https://github.com/Rafael-TOZATO/dio-spec-driven-development-hands-on
- Branch de entrega: `main`

## Evidências técnicas

- TypeScript: `npm run typecheck`
- Testes automatizados: `npm test` — 38 testes em 9 arquivos.
- Integridade da OpenWiki: `npm run check:wiki` — 46 páginas validadas.
- Auditoria de dependências: `npm audit --audit-level=low` — zero vulnerabilidades.
- WorldAdvisor: `uv run pytest -q` — 18 testes aprovados.

## Integração contínua

O workflow GitHub Actions `CI` está configurado para executar as verificações Node e Python em eventos de pull request e push na branch `main`.

Este arquivo registra os endereços de entrega e os comandos de validação. O resultado da execução GitHub Actions deve ser consultado no histórico oficial de workflows:
https://github.com/Rafael-TOZATO/dio-spec-driven-development-hands-on/actions
