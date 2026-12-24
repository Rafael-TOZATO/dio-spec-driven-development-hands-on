import { Module } from "@nestjs/common";
import { EventBusModule } from "../event-bus/event-bus.module.js";
import { KNOWLEDGE_INDEX } from "../../domain/knowledge/knowledge-index.js";
import { loadKnowledge } from "../../infrastructure/knowledge/knowledge-loader.js";
import { ProgressionAdvisorService } from "./progression-advisor.service.js";

/**
 * O advisor consome a base indicada por GAME_SLUG. O contrato e o motor
 * permanecem únicos; somente o KnowledgeIndex muda por jogo.
 */
@Module({
  imports: [EventBusModule],
  providers: [
    ProgressionAdvisorService,
    {
      provide: KNOWLEDGE_INDEX,
      useFactory: () => loadKnowledge(process.env.GAME_SLUG ?? "super-mario-world"),
    },
  ],
  exports: [ProgressionAdvisorService],
})
export class AdvisorModule {}
