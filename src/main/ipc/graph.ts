import type {
  GraphPayload,
  TaskWorkflowGraph,
  WorkflowDefinition,
} from "@shared/types";
import { buildGraph } from "../db/graph";
import { buildTaskWorkflowGraph } from "../db/task-graph";
import {
  deleteWorkflow,
  exportTaskGraphToWorkflow,
  getWorkflow,
  listWorkflows,
  saveWorkflow,
} from "../db/workflows";
import { optimizeWorkflowWithAI } from "../agent/workflow-copilot";
import type { Binder } from "../rpc/types";

export function registerGraphHandlers(bind: Binder): void {
  // Legacy graph
  bind("graph:get", (): GraphPayload => buildGraph());

  // Unified Metro-Rail Task Graph & Workflow handlers
  bind(
    "graph:getTasks",
    (_ctx, targetChatId?: unknown): TaskWorkflowGraph =>
      buildTaskWorkflowGraph(
        typeof targetChatId === "number" ? targetChatId : undefined,
      ),
  );

  bind(
    "graph:listWorkflows",
    (): WorkflowDefinition[] => listWorkflows(),
  );

  bind(
    "graph:getWorkflow",
    (_ctx, id: unknown): WorkflowDefinition | null => getWorkflow(String(id)),
  );

  bind(
    "graph:saveWorkflow",
    (_ctx, wf: unknown): WorkflowDefinition =>
      saveWorkflow(wf as WorkflowDefinition),
  );

  bind(
    "graph:deleteWorkflow",
    (_ctx, id: unknown): boolean => deleteWorkflow(String(id)),
  );

  bind(
    "graph:exportToWorkflow",
    (_ctx, graph: unknown, title?: unknown): WorkflowDefinition =>
      exportTaskGraphToWorkflow(
        graph as TaskWorkflowGraph,
        typeof title === "string" ? title : undefined,
      ),
  );

  bind(
    "graph:copilotOptimize",
    (
      _ctx,
      input: unknown,
    ): Promise<WorkflowDefinition> =>
      optimizeWorkflowWithAI(
        input as { prompt?: string; workflow?: WorkflowDefinition },
      ),
  );
}
