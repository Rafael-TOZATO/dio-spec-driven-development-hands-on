# Referência: contratos de eventos de gameplay

## Envelope recomendado

```json
{
  "eventId": "uuid",
  "eventType": "game.player.position_changed",
  "schemaVersion": 1,
  "gameSlug": "example-game",
  "sessionId": "session-identifier",
  "playerId": "player-identifier",
  "occurredAt": "2026-01-01T12:00:00.000Z",
  "payload": {}
}
```

O envelope é um modelo de referência. Preserve o contrato existente do projeto quando já houver um padrão equivalente.

## Regras de validação

- `eventId`: identificador estável para deduplicação.
- `eventType`: nome namespaced e versionamento explícito.
- `schemaVersion`: inteiro positivo.
- `gameSlug`: slug canônico selecionado no catálogo do projeto.
- `sessionId` e `playerId`: identificadores não vazios; evite PII.
- `occurredAt`: timestamp ISO-8601 com timezone.
- `payload`: validado por schema específico do evento.

## Semântica de entrega

Documente QoS, ordenação, retenção, retry e comportamento diante de duplicatas. QoS 1 permite entrega pelo menos uma vez, portanto consumidores precisam ser idempotentes ou declarar explicitamente a limitação.

## Recomendação explicável

```json
{
  "recommendationId": "stable-rule-result-id",
  "ruleId": "progression.unlock_next_area",
  "gameSlug": "example-game",
  "message": "Complete o objetivo pendente antes de avançar.",
  "evidence": [
    {
      "eventId": "source-event-id",
      "knowledgeRef": "wiki/area/objective"
    }
  ]
}
```

Não invente eventos, progresso, regra ou página de wiki. Quando não houver evidência suficiente, retorne estado inconclusivo.

## Casos mínimos de teste

1. Evento válido aceito.
2. Evento sem identificador rejeitado.
3. Versão desconhecida tratada explicitamente.
4. Timestamp inválido rejeitado.
5. Evento duplicado não altera duas vezes o perfil.
6. Evento fora de ordem tratado conforme política documentada.
7. Jogo desconhecido rejeitado sem fallback silencioso.
8. Recomendação contém regra e evidência rastreável.
