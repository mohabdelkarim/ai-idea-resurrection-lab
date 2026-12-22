# ---------------------------------------------------------------------------
# Repos to scan — curated list of high-traffic repos with many long-lived feature requests
# Prioritized by: issue volume, community size, viral potential
# ---------------------------------------------------------------------------
REPOS_TO_SCAN = [
    # 🔵 Tier 1 — Massive communities, highest viral potential
    "microsoft/vscode",
    "nodejs/node",
    "python/cpython",
    "rust-lang/rust",
    "golang/go",
    "microsoft/TypeScript",
    "react/react",
    "vuejs/vue",
    "llvm/llvm-project",

    # 🟡 Tier 2 — Strong communities, great technical depth
    "vercel/next.js",
    "denoland/deno",
    "sveltejs/svelte",
    "pallets/flask",
    "rails/rails",
    "docker/compose",
    "kubernetes/kubernetes",
    "neovim/neovim",

    # 🟢 Tier 3 — Focused communities, niche but high engagement
    "huggingface/transformers",
    "pytorch/pytorch",
    "psf/requests",
    "expressjs/express",
    "babel/babel",
    "webpack/webpack",
    "vitejs/vite",
    "prettier/prettier",
    "eslint/eslint",
    "ohmyzsh/ohmyzsh",
    "ansible/ansible",
    "hashicorp/terraform",
    "grafana/grafana",
    "prometheus/prometheus",
    "redis/redis",
    "supabase/supabase",
    "withastro/astro",
    "remix-run/remix",
    "tauri-apps/tauri",

    # 🟣 Tier 4 — AI/ML & Data Science (high demand, rapid evolution)
    "openai/openai-python",
    "langchain-ai/langchain",
    "microsoft/semantic-kernel",
    "run-llama/llama_index",
    "ollama/ollama",
    "ggml-org/llama.cpp",
    "open-webui/open-webui",
    "Comfy-Org/ComfyUI",
    "gradio-app/gradio",
    "streamlit/streamlit",

    # ⚪ Tier 5 — Dev tools & CLI (beloved by developers, lots of stale feature requests)
    "cli/cli",
    "charmbracelet/bubbletea",
    "nickel-lang/nickel",
    "BurntSushi/ripgrep",
    "sharkdp/bat",
    "sharkdp/fd",
    "ajeetdsouza/zoxide",
    "starship/starship",
    "zellij-org/zellij",
    "alacritty/alacritty",
]

MIN_UPVOTES = 20              # real, repeated demand
MONTHS_STALE_THRESHOLD = 12  # no activity for a year

MIN_QUALITY_BODY_CHARS = 80
MIN_ACCEPTABLE_IMPACT_SCORE = 4

# Top issues by reactions to keep per repo and scan (one search request).
MAX_ISSUES_PER_REPO = 100

MAX_DAILY_RESURRECTIONS = 1

# How many days before a repo can be picked again by the scanner.
# After mark_repo_used() is called, the repo is skipped for this many days.
REPO_ROTATION_COOLDOWN_DAYS = 28

# Diversity tuning for resurrection selection.
# If a repo appeared in the recent resurrection history within this window,
# it is deprioritized unless there are no better candidates.
REPO_DIVERSITY_LOOKBACK_DAYS = 90

# Cap the recent-history sample used for diversity calculations so one
# historically prolific repo does not dominate selection forever.
# Raised from 12 → 30 so the diversity window sees more history and
# avoids re-selecting repos like docker/ansible that already appeared many times.
RECENT_REPO_HISTORY_LIMIT = 30

APPROVED_TECHNOLOGY_TAGS = [
    "WebAssembly",
    "Rust async",
    "Go generics",
    "Python 3.13",
    "React RSC",
    "TypeScript 6",
    "Deno 2",
    "Node ESM",
    "WASM components",
    "AI/LLM integration",
    "Edge Runtime",
    "typescript",
    "python",
    "rust",
    "go",
    "javascript",
    "react",
    "node",
    "vscode-api",
    "vscode",
    "git",
    "extension",
    "cli",
    "api",
    "llm",
    "wasm",
    "webassembly",
    "async",
    "generics",
    "testing",
    "performance",
    "compiler",
    "lsp",
    "tree-sitter",
    "ui",
    "ux",
    "dx",
    "devtools",
    "kubernetes",
    "docker",
    "terraform",
    "ansible",
    "redis",
    "postgres",
    "graphql",
    "grpc",
    "websocket",
    "http",
    "css",
    "html",
    "svg",
    "accessibility",
    "i18n",
    "security",
    "auth",
    "oauth",
    "langchain",
    "llama",
    "ollama",
    "openai",
    "rag",
    "embeddings",
    "agents",
    "fine-tuning",
]

RESURRECTION_BASE_FOLDER = "resurrections"
GRAVEYARD_FOLDER = "graveyard"
STATS_FOLDER = "stats"
STATS_FILE = "stats/progress.json"
TEMPLATES_FOLDER = "templates"

BOT_NAME = "Resurrection Bot 🧬"

SCORE_CARD_FILENAME = "score_card.svg"

# Version 1 analyses were generated from closed issues without source checks and
# are kept as an archive. Version 2 requires an open issue and verified quotes.
PIPELINE_VERSION = 2

REPO_URL = "https://github.com/mohabdelkarim/ai-idea-resurrection-lab"
SITE_URL = "https://mohabdelkarim.github.io/ai-idea-resurrection-lab/"
