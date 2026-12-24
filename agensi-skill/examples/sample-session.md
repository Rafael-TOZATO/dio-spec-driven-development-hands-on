# Exemplo de sessão

## Solicitação

"Analise este projeto de jogo, implemente um perfil de jogador casual e recomende o próximo objetivo com justificativa rastreável."

## Comportamento esperado do agente

1. Inspecionar a estrutura do projeto e localizar os eventos existentes.
2. Identificar os dados necessários para o perfil casual, sem criar eventos fictícios.
3. Especificar regra determinística e critérios de aceitação.
4. Implementar a regra no domínio, isolada do broker.
5. Criar testes para jogador sem eventos, eventos válidos, duplicatas e dados incompletos.
6. Executar testes e validações disponíveis.
7. Retornar recomendação com ruleId e referências de evidência.

## Exemplo de saída ilustrativa

**Status:** EXEMPLO — não representa execução real.

- Perfil: casual.
- Regra: `profile.classify.casual`.
- Recomendação: explorar o objetivo disponível da área atual.
- Evidência: eventos de sessão presentes no fixture de teste.
- Validação: deve ser substituída pelos resultados reais do projeto analisado.
