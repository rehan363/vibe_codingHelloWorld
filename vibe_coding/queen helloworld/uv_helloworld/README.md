# UV Hello World

A simple hello world project demonstrating the use of uv, the extremely fast Python package installer and resolver.

## Getting Started

1. Make sure you have uv installed:
   ```bash
   pip install uv
   ```

2. Install project dependencies:
   ```bash
   uv sync
   ```

3. Run the hello world script:
   ```bash
   uv run hello
   ```

Alternatively, you can run the script directly:
```bash
uv run hello_world.py
```

## About uv

uv is an extremely fast Python package installer and resolver, written in Rust. It's designed to be a drop-in replacement for pip and pip-tools.