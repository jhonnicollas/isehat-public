#!/usr/bin/env python3
"""Generate iSehat architecture and flow diagrams as PNG using Graphviz."""

import os
import subprocess
from pathlib import Path

HERE = Path(__file__).parent

DOT_COMMON = """
    graph [fontname="Segoe UI,Roboto,Helvetica,Arial", fontsize=14, rankdir=LR, nodesep=0.6, ranksep=1.2, splines=ortho, bgcolor="white"];
    node [fontname="Segoe UI,Roboto,Helvetica,Arial", shape=box, style="rounded,filled", fontsize=11, margin="0.15,0.08"];
    edge [fontname="Segoe UI,Roboto,Helvetica,Arial", fontsize=10, color="#546e7a"];
"""

COLORS = {
    "user": "#e3f2fd",
    "frontend": "#e8f5e9",
    "worker": "#fff3e0",
    "ai": "#f3e5f5",
    "data": "#e0f7fa",
    "external": "#fce4ec",
    "safe": "#2e7d32",
    "warn": "#f57c00",
    "danger": "#c62828",
    "neutral": "#546e7a",
}

def render(name: str, dot_body: str):
    dot_path = HERE / f"{name}.dot"
    png_path = HERE / f"{name}.png"
    dot_content = f"digraph {name.replace('-', '_')} {{\n{DOT_COMMON}\n{dot_body}\n}}"
    dot_path.write_text(dot_content)
    subprocess.run(["dot", "-Tpng", "-o", str(png_path), str(dot_path)], check=True)
    print(f"Generated {png_path}")

# 1. System Architecture
system_arch = f"""
    rankdir=TB;
    node [style="rounded,filled"];

    subgraph cluster_users {{
        label="Users"; style=filled; color="#e3f2fd"; bgcolor="#e3f2fd";
        Visitor [label="Public Visitor", fillcolor="{COLORS['user']}"];
        User [label="End User", fillcolor="{COLORS['user']}"];
        Editor [label="Content Editor", fillcolor="{COLORS['user']}"];
    }}

    subgraph cluster_frontends {{
        label="Frontends (Cloudflare Pages)"; style=filled; color="#e8f5e9"; bgcolor="#e8f5e9";
        Site [label="Public Website\\n(Astro SSG)", fillcolor="{COLORS['frontend']}"];
        App [label="End-User App\\n(React SPA + PWA)", fillcolor="{COLORS['frontend']}"];
        Content [label="Content Engine\\n(Admin)", fillcolor="{COLORS['frontend']}"];
    }}

    subgraph cluster_workers {{
        label="Backend Workers"; style=filled; color="#fff3e0"; bgcolor="#fff3e0";
        W1 [label="Worker #1\\nAPI Gateway", fillcolor="{COLORS['worker']}"];
        W2 [label="Worker #2\\nAI Orchestrator", fillcolor="{COLORS['ai']}"];
        W3 [label="Worker #3\\nJobs", fillcolor="{COLORS['worker']}"];
        W4 [label="Worker #4\\nWebhooks", fillcolor="{COLORS['worker']}"];
        W5 [label="Worker #5\\nContent Backend", fillcolor="{COLORS['worker']}"];
    }}

    subgraph cluster_data {{
        label="Data & AI"; style=filled; color="#e0f7fa"; bgcolor="#e0f7fa";
        D1 [label="Shared D1", fillcolor="{COLORS['data']}"];
        R2 [label="R2 Storage", fillcolor="{COLORS['data']}"];
        Vectorize [label="Vectorize\\nAI Memory", fillcolor="{COLORS['data']}"];
        KV [label="KV Cache", fillcolor="{COLORS['data']}"];
        ContentD1 [label="Content D1\\n(separate)", fillcolor="{COLORS['data']}"];
    }}

    WhatsApp [label="WhatsApp Engine\\n(Baileys VPS)", fillcolor="{COLORS['external']}"];

    Visitor -> Site;
    User -> App;
    Editor -> Content;

    Site -> W1;
    App -> W1;
    Content -> W5;

    W1 -> W2 [label="service binding"];
    W1 -> D1;
    W1 -> R2;
    W2 -> D1;
    W2 -> Vectorize;
    W2 -> KV;
    W3 -> D1;
    W3 -> R2;
    W4 -> D1;
    W4 -> WhatsApp;
    W5 -> ContentD1;
"""

# 2. Request Flow
request_flow = f"""
    rankdir=LR;
    subgraph cluster_standard {{
        label="Standard Request"; style=filled; color="#e3f2fd"; bgcolor="#e3f2fd";
        S1 [label="User logs\\nmeasurement", fillcolor="white"];
        S2 [label="App → Pages\\nFunction", fillcolor="white"];
        S3 [label="Worker #1\\nvalidates & stores", fillcolor="white"];
        S4 [label="Rule engine\\nseverity", fillcolor="white"];
        S5 [label="Response", fillcolor="white"];
        S1 -> S2 -> S3 -> S4 -> S5;
    }}

    subgraph cluster_ai {{
        label="AI Clinical Chat"; style=filled; color="#f3e5f5"; bgcolor="#f3e5f5";
        A1 [label="User asks\\nquestion", fillcolor="white"];
        A2 [label="Worker #1 → #2", fillcolor="white"];
        A3 [label="Pre-LLM\\nred-flag check", fillcolor="white"];
        A4 [label="LLM + 13-detector\\nsafety runtime", fillcolor="white"];
        A5 [label="Safe response", fillcolor="white"];
        A1 -> A2 -> A3 -> A4 -> A5;
    }}

    subgraph cluster_whatsapp {{
        label="WhatsApp Flow"; style=filled; color="#fce4ec"; bgcolor="#fce4ec";
        W1n [label="User sends\\nmessage", fillcolor="white"];
        W2n [label="Baileys VPS", fillcolor="white"];
        W3n [label="Worker #4", fillcolor="white"];
        W4n [label="Worker #1/#2", fillcolor="white"];
        W5n [label="Reply sent", fillcolor="white"];
        W1n -> W2n -> W3n -> W4n -> W5n;
    }}

    cluster_standard -> cluster_ai [style=invis];
    cluster_ai -> cluster_whatsapp [style=invis];
"""

# 3. Data Boundaries
data_boundaries = f"""
    rankdir=LR;
    node [shape=box, style="rounded,filled"];
    subgraph cluster_stores {{
        label="Data Stores"; color="#e0f7fa"; bgcolor="#e0f7fa";
        D1_Store [label="Shared D1", fillcolor="white"];
        ContentD1_Store [label="Content D1", fillcolor="white"];
        Vectorize_Store [label="Vectorize", fillcolor="white"];
        KV_Store [label="KV", fillcolor="white"];
        R2_Store [label="R2", fillcolor="white"];
        VPS_Store [label="WhatsApp VPS", fillcolor="white"];
    }}

    subgraph cluster_access {{
        label="Access Matrix"; color="#f5f5f5"; bgcolor="#f5f5f5";
        W1_Store [label="Worker #1", fillcolor="{COLORS['worker']}"];
        W2_Store [label="Worker #2", fillcolor="{COLORS['worker']}"];
        W3_Store [label="Worker #3", fillcolor="{COLORS['worker']}"];
        W4_Store [label="Worker #4", fillcolor="{COLORS['worker']}"];
        W5_Store [label="Worker #5", fillcolor="{COLORS['worker']}"];
    }}

    D1_Store -> W1_Store [color="{COLORS['safe']}"];
    D1_Store -> W2_Store [color="{COLORS['safe']}"];
    D1_Store -> W3_Store [color="{COLORS['safe']}"];
    D1_Store -> W4_Store [color="{COLORS['safe']}"];

    ContentD1_Store -> W5_Store [color="{COLORS['safe']}"];

    Vectorize_Store -> W2_Store [color="{COLORS['safe']}"];
    KV_Store -> W2_Store [color="{COLORS['safe']}"];

    R2_Store -> W1_Store [color="{COLORS['safe']}"];
    R2_Store -> W3_Store [color="{COLORS['safe']}"];
    R2_Store -> W4_Store [color="{COLORS['safe']}"];

    VPS_Store -> W4_Store [color="{COLORS['safe']}"];
"""

# 4. AI Safety Pipeline
safety_pipeline = f"""
    rankdir=LR;
    PreCheck [label="Pre-LLM Checks\\n(red-flag, injection)", fillcolor="{COLORS['warn']}"];
    LLM [label="LLM", fillcolor="{COLORS['ai']}"];
    Detectors [label="13-Detector\\nSafety Runtime", fillcolor="{COLORS['warn']}"];
    Decision [shape=box, label="Decision", fillcolor="{COLORS['data']}"];

    PreCheck -> LLM [label="safe"];
    LLM -> Detectors;
    Detectors -> Decision [label="ALLOW / REWRITE / BLOCK / FLAG / EMERGENCY / DEGRADE"];
"""

# 5. Model Routing
model_routing = f"""
    rankdir=TB;
    Gateway [label="AI Gateway", fillcolor="{COLORS['data']}"];
    Primary [label="Primary\\nExternal Provider", fillcolor="{COLORS['safe']}"];
    Secondary [label="Secondary\\nExternal Provider", fillcolor="{COLORS['warn']}"];
    Fallback [label="Fallback\\nWorkers AI", fillcolor="{COLORS['danger']}"];

    Gateway -> Primary [label="1st"];
    Primary -> Secondary [label="fail"];
    Secondary -> Fallback [label="fail"];
"""

# 6. WhatsApp Flow
whatsapp_flow = f"""
    rankdir=LR;
    subgraph cluster_inbound {{
        label="Inbound"; style=filled; color="#e8f5e9"; bgcolor="#e8f5e9";
        I1 [label="User sends\\nmessage", fillcolor="white"];
        I2 [label="Baileys VPS", fillcolor="white"];
        I3 [label="Worker #4", fillcolor="white"];
        I4 [label="Worker #1/#2", fillcolor="white"];
        I5 [label="Reply via\\nBaileys", fillcolor="white"];
        I1 -> I2 -> I3 -> I4 -> I5;
    }}

    subgraph cluster_outbound {{
        label="Outbound"; style=filled; color="#fff3e0"; bgcolor="#fff3e0";
        O1 [label="Worker #1/#3\\ntriggers", fillcolor="white"];
        O2 [label="Baileys VPS", fillcolor="white"];
        O3 [label="User receives\\nmessage", fillcolor="white"];
        O1 -> O2 -> O3;
    }}
"""

if __name__ == "__main__":
    render("system-architecture", system_arch)
    render("request-flow", request_flow)
    render("data-boundaries", data_boundaries)
    render("ai-safety-pipeline", safety_pipeline)
    render("model-routing", model_routing)
    render("whatsapp-flow", whatsapp_flow)
    print("All diagrams generated.")
