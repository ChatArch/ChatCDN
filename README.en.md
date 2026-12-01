<div align="center">
    <a href="https://pypi.python.org/pypi/ChatCDN">
        <img src="https://img.shields.io/pypi/v/ChatCDN.svg" alt="PyPI version" />
    </a>
    <a href="https://github.com/ChatArch/ChatCDN/actions/workflows/ci.yml">
        <img src="https://github.com/ChatArch/ChatCDN/actions/workflows/ci.yml/badge.svg" alt="Tests" />
    </a>
    <a href="https://arch.gh.wzhecnu.cn/ChatCDN/">
        <img src="https://img.shields.io/badge/docs-mkdocs-blue.svg" alt="Documentation" />
    </a>
</div>

<div align="center">

[English](README.en.md) | [简体中文](README.md)
</div>

# ChatCDN

ChatArch CDN tooling package.


Documentation entry: <https://arch.gh.wzhecnu.cn/ChatCDN/en/>

Choose documentation by scenario:

| Scenario | Document |
| --- | --- |
| Install the package, run the CLI, and confirm it works | `docs/cli-tree.en.md` |
| Check first-class capabilities and current boundaries | `docs/capability-map.en.md` |
| Call package behavior directly from Python | `docs/interface-tree.md` |

## ChatEnv type alias

Use `chatenv status -t cdn` or `chatenv cat -t cdn` to select configuration. `cdn` and the existing `chatcdn` aliases share the original `Chatcdn` profile namespace. No second configuration store or executable command is created.

## Quick Start

```bash
pip install -e ".[dev]"
chatcdn --help
chatcdn --version
chatcdn --tree
chatcdn --tree-brief
python -m pytest -q
python -m build
```

## CLI Contract

This template depends on `chatstyle>=0.2.0,<0.3.0` and `chatenv>=0.2.10,<0.3.0`. New commands should prefer:

- `add_tree_option()` for the shared Click command tree; `--tree` includes parameter signatures by default, while `--tree-brief` keeps command nodes and descriptions without signatures.
- `CommandSchema` / `CommandField` for inputs.
- `add_interactive_option()` for the shared `-i/-I` switch.
- `resolve_command_inputs()` for missing args, defaults, TTY behavior, and validation.
- Generate `config.py` and a `chatenv.configs` entry point by default so the package is ChatEnv-discoverable; use `--without-chatenv-provider` only when ChatEnv integration is intentionally not needed.

## Layout

- `src/`: package source code
- `tests/code-tests/`: code tests and migrated historical tests
- `tests/cli-tests/`: real CLI tests, doc-first
- `tests/mock-cli-tests/`: mock/fake CLI tests, doc-first
- `docs/`: long-lived project docs built by mkdocs

## Development Notes

See `DEVELOP.md` and `AGENTS.md` before expanding the scaffold.
