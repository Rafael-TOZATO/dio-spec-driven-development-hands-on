---
title: "Sonic the Hedgehog 2 — schema do conhecimento"
type: "Referência"
sources:
  - id: sonic2-gameplay-observation
    resource: "Sonic the Hedgehog 2 (1992), sequência de zonas, atos e chefes"
---

# Sonic the Hedgehog 2 — schema do conhecimento

O segundo jogo utiliza os mesmos tipos de entidade consumidos pelo motor compartilhado: áreas, níveis e chefes. Os identificadores são kebab-case e a prosa permanece em pt-BR.

| Tipo | Campos obrigatórios | Uso |
|---|---|---|
| area | id, name, order, unlocks | Zona do jogo |
| level | id, name, area, kind, exits, prerequisites, rewards, boss | Ato de uma zona |
| boss | id, name, castle, defeated-unlocks | Chefe associado ao ato final |

## Decisão de modelagem

O ato final de cada zona é representado como um nível com `boss: true`. O campo `castle` do tipo boss é mantido por compatibilidade com o contrato canônico do índice, embora represente o ato de chefe em Sonic 2. Não são criados tópicos MQTT específicos de Sonic.

## Limites desta primeira fatia

A base cobre Emerald Hill Zone e Chemical Plant Zone. Rotas alternativas, fases especiais, coleta de Chaos Emeralds e estados de transformação não são modelados nesta entrega inicial.
