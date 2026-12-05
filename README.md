# Build your own Docker (Python)

Run commands in isolated containers built from real Docker Hub images.

## Overview

Containers feel like magic until you build one. In this course you write a small container runtime that runs a command, isolates its filesystem and processes, and finally pulls a real image from Docker Hub and runs commands inside it.

## Quick start

```sh
./your_docker.sh setup
```

## Milestones

- [ ] Run a program
- [ ] Pass output through
- [ ] **Pass the exit code through** — Process runner with stdio & exit codes (`v0.3.0`)
- [ ] Build the box
- [ ] Lock the child in the box
- [ ] **Give it its own process IDs** — Filesystem & PID namespace isolation (`v0.6.0`)
- [ ] **Run inside a real root filesystem** — Real Linux rootfs container runtime (`v0.8.0`)
- [ ] Ask the registry for a token
- [ ] Read the image manifest
- [ ] **Pull and run a real image** — Complete Docker runtime with Registry pull (`v1.0.0`)

---

Built step by step in [Build Lab](https://github.com) — edit this README with architecture notes, benchmarks, and usage examples as you ship milestones.
