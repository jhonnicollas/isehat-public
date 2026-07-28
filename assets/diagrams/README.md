# Architecture Diagrams

This directory contains architecture and flow diagrams for iSehat.

## Contents

| Diagram | File | Status | Description |
|---|---|---|---|
| System architecture | system-architecture.png | ✅ Captured | Nine-component topology |
| Request flow | request-flow.png | ✅ Captured | Standard + AI + WhatsApp request flows |
| Data boundary map | data-boundaries.png | ✅ Captured | Cross-component data access |
| AI safety pipeline | ai-safety-pipeline.png | ✅ Captured | Pre-LLM checks + 13-detector post-LLM |
| Model routing | model-routing.png | ✅ Captured | AI Gateway 3-tier fallback chain |
| WhatsApp flow | whatsapp-flow.png | ✅ Captured | Inbound + outbound WhatsApp message flow |

## Source

All diagrams are generated from `generate-diagrams.py` using Graphviz. They are derived from the documentation in:
- [System Architecture](../docs/06_SYSTEM_ARCHITECTURE.md)
- [Data Flow](../docs/08_DATA_FLOW.md)
- [AI Safety](../docs/10_AI_SAFETY.md)

To regenerate the diagrams after updating the source, run:

```bash
cd assets/diagrams
python3 generate-diagrams.py
```

## Usage

Use these diagrams in documentation or investor materials. For example:

```markdown
![System Architecture](system-architecture.png)
```
