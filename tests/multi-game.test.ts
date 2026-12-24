import { describe, expect, it } from "vitest";
import { loadKnowledge } from "../src/infrastructure/knowledge/knowledge-loader.js";
import { areasInOrder } from "../src/domain/knowledge/knowledge-index.js";
import {
  emptyWorldState,
  nextGoalArea,
  observeWorld,
  progressionRecommendation,
} from "../src/domain/progression/progression-rules.js";

describe("Sonic 2 — integração multi-jogo", () => {
  const index = loadKnowledge("sonic-the-hedgehog-2", "openwiki");

  it("carrega zonas, atos e chefe pelo knowledge-loader compartilhado", () => {
    expect(index.game).toBe("sonic-the-hedgehog-2");
    expect(areasInOrder(index).map((area) => area.id)).toEqual([
      "emerald-hill-zone",
      "chemical-plant-zone",
    ]);
    expect(index.levels).toHaveLength(4);
    expect(index.levels.find((level) => level.id === "emerald-hill-zone-act-2")?.boss).toBe(true);
    expect(index.bosses[0]?.id).toBe("dr-robotnik");
  });

  it("avança para a próxima zona quando o ato de chefe é concluído", () => {
    const state = emptyWorldState("sonic-session", "casual");
    const afterBoss = observeWorld(state, {
      type: "game/telemetry/level_completed",
      ts: 1200,
      data: { level: "emerald-hill-zone-act-2", exit: "normal" },
    }, index);

    expect(afterBoss.bossesDefeated).toContain("emerald-hill-zone-act-2");
    expect(nextGoalArea(index, afterBoss)?.area).toBe("chemical-plant-zone");
  });

  it("usa o motor compartilhado e referencia a wiki do jogo selecionado", () => {
    const state = emptyWorldState("sonic-session", "casual");
    const goal = nextGoalArea(index, state);
    const recommendation = progressionRecommendation(index, state);

    expect(goal?.area).toBe("emerald-hill-zone");
    expect(recommendation?.message).toContain("Emerald Hill Zone Act 2");
    expect(recommendation?.evidence.wikiPage).toBe(
      "openwiki/sonic-the-hedgehog-2/areas/emerald-hill-zone.md",
    );
  });
});
