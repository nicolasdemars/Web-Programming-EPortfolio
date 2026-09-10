# Git hooks

This repository keeps its deterministic Git hook in `.githooks/`. Enable it with:

```sh
git config core.hooksPath .githooks
```

The pre-commit hook blocks direct commits on `main` and allows commits on feature branches.
