# Game Copilot Architect — Agensi Skill

Skill para agentes de desenvolvimento que precisam projetar, implementar e validar pipelines de inteligência de gameplay.

## Capacidades

1. Especifica contratos tipados de telemetria e eventos de gameplay.
2. Orienta a implementação de profiling determinístico e recomendações de progressão explicáveis.
3. Estrutura adaptadores de event bus, incluindo MQTT, com tratamento de ciclo de vida e entrega.
4. Valida bases de conhecimento por jogo e rastreia evidências das recomendações.
5. Define testes unitários, integração, segurança e critérios de release.

## Compatibilidade

- Agentes compatíveis com o formato SKILL.md.
- Projetos com TypeScript/Node.js ou Python, adaptando os comandos à stack existente.
- MQTT/EMQX é opcional para o núcleo determinístico; testes de domínio não devem depender de broker.
- Não exige servidor hospedado pelo autor, chave privada, assinatura externa ou clone deste repositório.

## Instalação e uso

Envie o ZIP gerado pelo script de empacotamento pelo Creator Dashboard da Agensi. O arquivo SKILL.md deve estar diretamente na raiz do ZIP, acompanhado dos diretórios references/ e examples/ e dos arquivos de documentação incluídos.

Após a aprovação, solicite ao agente: "Use Game Copilot Architect para revisar a telemetria e implementar um advisor determinístico neste projeto."

## Limites

A skill orienta e executa trabalho no projeto do comprador por meio do agente compatível. Ela não hospeda broker, não fornece infraestrutura de gameplay em nuvem e não inclui assets proprietários de jogos.

## Validação

O pacote inclui um SKILL.md com frontmatter YAML, documentação de compatibilidade e critérios explícitos para PASS, FAIL e NOT RUN. A aprovação final depende do scanner e da revisão manual da Agensi.
