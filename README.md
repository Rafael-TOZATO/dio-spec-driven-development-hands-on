<p align="center">
  <img src="banner_game.gif" alt="Game Copilot — Telemetria, barramento MQTT, motor de regras e recomendações" width="100%" />
</p>

<h1 align="center">Game Copilot</h1>

<p align="center">
  <strong>Telemetria de gameplay → barramento de eventos → motor de regras determinístico → recomendações no console</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/release-v0.8-7c3aed?style=for-the-badge" alt="Release v0.8" />
  <img src="https://img.shields.io/badge/Node.js-22%2B-339933?style=for-the-badge&logo=node.js&logoColor=white" alt="Node.js 22+" />
  <img src="https://img.shields.io/badge/TypeScript-strict-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/NestJS-MQTT%20Microservice-E0234E?style=for-the-badge&logo=nestjs&logoColor=white" alt="NestJS" />
  <img src="https://img.shields.io/badge/MQTT-EMQX%20%7C%20QoS%201-00B1B0?style=for-the-badge" alt="MQTT EMQX" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Vitest-tests-6E9F18?style=flat-square&logo=vitest&logoColor=white" alt="Vitest" />
  <img src="https://img.shields.io/badge/Podman-compose-892CA0?style=flat-square&logo=podman&logoColor=white" alt="Podman Compose" />
  <img src="https://img.shields.io/badge/OpenWiki-OKF%20Graph-0ea5e9?style=flat-square" alt="OpenWiki" />
  <img src="https://img.shields.io/badge/Python-WorldAdvisor%20(MCP)-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python MCP" />
  <img src="https://img.shields.io/badge/Spec--Driven-DIO-f59e0b?style=flat-square" alt="Spec-Driven Development" />
  <img src="https://img.shields.io/badge/Deploy-Vercel-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel" />
</p>

<p align="center">
  <a href="#como-executar">Executar</a> ·
  <a href="#o-que-roda-hoje-v08">Componentes</a> ·
  <a href="#estrutura">Arquitetura</a> ·
  <a href="#documentação">Docs</a> ·
  <a href="https://game-copilot-slides.vercel.app">Slides</a>
</p>

> **Curso:** [Spec-Driven Development (DIO)](https://github.com/thpoiani/dio-spec-driven-development) · **Slides:** [Spec-Driven Development: da spec ao produto](https://thpoiani.github.io/dio-spec-driven-development-hands-on/)

Desenvolvido em estágios — um por ticket —, cada ciclo segue as Skills do Matt Pocock:

`[@grill-with-docs]` → `[@to-spec]` → `[@to-tickets]` → `[@implement / @tdd / @code-review]` → `[@retro]`

---

## Publicação e validação

- **Apresentação:** [Game Copilot — apresentação](https://game-copilot-slides.vercel.app)
- **Pipeline (`main`):** executa `npm run typecheck`, `npm test` e `npm run check:wiki` antes de publicar `slides/`.
- **Registro de validação (24/12/2026):** [docs/validation/2026-12-24.md](./docs/validation/2026-12-24.md)

---

## Como executar

**Pré-requisitos:** **Node 22+**, **npm** e **Podman com `podman compose`** (broker MQTT na porta `1883`).

```bash
npm install
