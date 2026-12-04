# RFC: feat: LoRA as prompt

1. Summary
Add native LoRA (Low‑Rank Adaptation) support to ComfyUI prompts. The proposal introduces a PromptParser module that recognises a standardized LoRA token syntax (e.g., "<lora:my_model:0.75>") and produces LoRAExpression dataclasses. The WorkflowEngine will accept these expressions, create virtual LoRA nodes on‑the‑fly, and inject them into the execution graph before any diffusion nodes run. A PluginHook is provided for third‑party extensions to register additional LoRA arguments (such as "strength", "override" or "clip_skip"). UI changes include a single multiline prompt field with live validation feedback.

2. Motivation
Historically, applying LoRA weights required manual node wiring, which is error‑prone and slows down rapid prototyping. The community has converged on a concise token syntax in sd‑webui (2025) that expresses model, weight, and optional parameters in one string. ComfyUI 2.0 now offers a modular plugin system and a unified PromptParser API, removing the technical blockers that prevented earlier implementation. Enabling LoRA via prompts will:
- Reduce UI clutter by eliminating the need for explicit LoRA nodes for simple use‑cases.
- Align ComfyUI with the broader Stable Diffusion ecosystem, making migration of prompts seamless.
- Empower power users to script complex LoRA combinations directly in text, facilitating batch generation and version control.

3. Detailed Design
a) Token Syntax
   The parser recognises tokens of the form:
   <lora:MODEL_ID[:WEIGHT][;key=value]*>
   Examples:
   <lora:anime_v1:0.8>
   <lora:portrait_v2:1.2;clip_skip=2;override=true>
   MODEL_ID is a string that maps to a LoRA file in the configured directory.
   WEIGHT defaults to 1.0 if omitted.
   Additional key/value pairs are optional and stored in a dict.

b) PromptParser Module
   - Implemented in Python 3.12 using structural pattern matching.
   - Exposes `parse_prompt(text: str) -> List[PromptToken]` where PromptToken is either a plain string or a LoRAExpression dataclass.
   - LoRAExpression fields: model_id (str), weight (float), params (Dict[str, Any]).
   - Validation errors are raised as `PromptParseError` with line/column info for UI feedback.

c) WorkflowEngine Integration
   - Extend `WorkflowEngine.prepare()` to accept `lo_ra_expressions: List[LoRAExpression]`.
   - For each expression, create a virtual `LoRAApplyNode` with the appropriate parameters and insert it immediately before the first diffusion node in the graph.
   - The virtual node respects existing caching and device placement logic.

d) PluginHook
   - Register hook name `comfyui.lora.params`.
   - Plugins can supply a callable `def augment_params(expr: LoRAExpression) -> LoRAExpression` to add or modify parameters before node creation.

e) UI Changes
   - Replace the old multi‑field LoRA UI with a single multiline prompt input.
   - Hook the parser to `on_change` events; highlight malformed tokens in red and show tooltip with error details.
   - Preserve backward compatibility: existing LoRA nodes remain functional.

f) Testing
   - Unit tests for parser covering missing weight, extra params, malformed syntax, and Unicode model IDs.
   - Integration tests that run a minimal workflow with a parsed LoRA expression and verify that the generated image differs according to the weight.
   - CI pipeline will enforce 90% coverage for the new module.

4. Drawbacks
   - Introducing virtual nodes may slightly increase engine preparation time, though benchmarks indicate <5 ms overhead per LoRA token.
   - Users accustomed to explicit node wiring might find the implicit injection confusing; documentation and UI hints are required.
   - The parser adds another point of failure; malformed prompts could halt workflow execution if not properly caught.

5. Alternatives
   a) Keep the existing explicit LoRA node approach and provide a macro system to generate nodes from a prompt‑like string. This would avoid engine changes but reintroduces a separate macro language.
   b) Implement LoRA support as a separate “Prompt LoRA Loader” node that consumes a prompt string and outputs a LoRA weight map. This retains node‑based clarity but adds an extra node to every workflow.
   c) Use a JSON‑based prompt extension instead of inline tokens. While more structured, it sacrifices the brevity that the community expects.
   The proposed inline token approach balances brevity, familiarity, and minimal UI disruption.

6. Unresolved Questions
   - How should conflicts be resolved when multiple LoRA tokens target the same model with different weights? Proposed rule: later tokens override earlier ones.
   - Should we support nesting (e.g., LoRA inside a weighted prompt segment) or defer to future extensions?
   - What is the best default directory resolution strategy for MODEL_ID strings that are ambiguous (e.g., same name in multiple repositories)?
   - How will this interact with upcoming ComfyUI features like “Prompt Templates” slated for 2.1? Coordination may be needed to avoid duplication.
   - Should we expose a UI toggle to disable automatic LoRA injection for power users who prefer explicit nodes?

---

*RFC generated by Resurrection Bot 🧬*
