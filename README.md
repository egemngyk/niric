# Niric

> Niri Configuration Compiler

Niric is a modular configuration build system designed for the
[Niri Wayland compositor](https://github.com/YaLTeR/niri).

Instead of maintaining one large and difficult-to-manage configuration file,
Niric allows users to split their Niri configuration into independent modules,
automatically resolve dependencies, validate changes, create build history and
safely deploy configurations.

---

# Overview

Modern desktop configurations can grow very large.

A single Niri configuration may eventually contain:

- Output settings
- Input configuration
- Window rules
- Layout settings
- Animations
- Key bindings
- Startup commands
- Environment variables
- Custom scripts

Managing everything inside one file becomes difficult.

Niric transforms configuration management into a controlled build workflow.

```
Source Files

↓

Scan

↓

Validate

↓

Dependency Resolution

↓

Build

↓

History

↓

Deploy

↓

Reload Niri
```

---

# Why Niric?

Traditional configuration management has several problems:

- Large configuration files become difficult to maintain
- Dependencies between sections are unclear
- Changes can break the desktop environment
- No built-in rollback system exists
- Previous working configurations are lost
- Testing changes is risky

Niric solves these problems by treating configuration as a build process.

---

# Features

## Modular Configuration

Split your configuration into logical modules.

Example:

```
modules/

├── environment.kdl
├── outputs.kdl
├── input.kdl
├── layout.kdl
├── animations.kdl
├── window-rules.kdl
└── startup.kdl
```

Each file represents one responsibility.

---

# Dependency Management

Modules can define dependencies.

Example:

`animations.kdl`

```kdl
// @name animations
// @require layout

animations {
    enable
}
```

Niric automatically determines the correct loading order.

Example:

```
variables

↓

layout

↓

animations
```

No manual ordering is required.

---

# Validation System

Before deployment Niric validates the configuration.

Checks:

- Missing modules
- Invalid metadata
- Duplicate module names
- Circular dependencies
- Broken requirements
- Invalid configuration structure

A failed build can never replace the active configuration.

---

# Build History

Every successful build is stored.

Example:

```
output/

├── build-000001.kdl
├── build-000002.kdl
├── build-000003.kdl
└── active.kdl
```

Each build represents a known working state.

---

# Rollback System

Any previous build can be restored.

Example:

```bash
niric rollback 15
```

Process:

```
build-000015.kdl

↓

active.kdl

↓

Deploy

↓

Reload Niri
```

Rollback does not rebuild the configuration.

---

# Watch Mode

Niric can monitor configuration changes.

Example:

```
Edit layout.kdl

↓

Watcher detects change

↓

Build starts

↓

Validation

↓

Deploy

↓

Reload
```

---

# Safe Deployment

Niric never directly overwrites the active configuration.

The deployment process:

```
Generate temporary build

↓

Validate

↓

Store build

↓

Update active build

↓

Deploy

↓

Reload
```

If anything fails:

```
Previous configuration remains active.
```

---

# Checksum System

Niric uses checksums to avoid unnecessary operations.

Example:

```
Generated configuration

↓

SHA256

↓

Compare

↓

Same?

↓

Skip reload
```

This prevents unnecessary Niri reloads.

---

# Project Structure

Example:

```
niric/

├── niric.py
├── watcher.py
│
├── core/
│
├── commands/
│
├── modules/
│
├── binds/
│
├── themes/
│
├── scripts/
│
├── output/
│
├── cache/
│
├── tests/
│
├── README.md
├── PROJECT.md
└── TASKS.md
```

---

# Directory Explanation

## core/

Contains the main engine.

Examples:

```
scanner

validator

dependency resolver

builder

writer

deployment

history
```

---

## modules/

Contains Niri configuration modules.

Example:

```
layout.kdl

input.kdl

outputs.kdl
```

---

## binds/

Contains keyboard and mouse bindings.

Example:

```
apps.kdl

windows.kdl

media.kdl

workspaces.kdl
```

---

## themes/

Contains visual themes.

Example:

```
default.kdl

catppuccin.kdl

gruvbox.kdl
```

---

## scripts/

Contains helper scripts used by Niri.

Example:

```
wallpaper.sh

screenshot.sh
```

---

## output/

Contains generated builds.

Example:

```
build-000001.kdl

build-000002.kdl

active.kdl
```

---

## cache/

Contains temporary runtime data.

Example:

```
checksum

state.json

logs
```

Cache can be deleted safely.

---

# Configuration Example

Module:

```
modules/layout.kdl
```

```kdl
// @name layout
// @require variables

layout {
    gaps 8
}
```

Another module:

```
modules/animations.kdl
```

```kdl
// @name animations
// @require layout

animations {
    enable
}
```

Niric builds:

```
variables

↓

layout

↓

animations
```

automatically.

---

# Commands

Planned command interface:

## Build

Create a new configuration build.

```bash
niric build
```

---

## Validate

Check configuration without deploying.

```bash
niric validate
```

---

## Watch

Automatically rebuild on changes.

```bash
niric watch
```

---

## Reload

Reload current Niri configuration.

```bash
niric reload
```

---

## History

Show previous builds.

```bash
niric history
```

---

## Rollback

Restore an older build.

```bash
niric rollback <id>
```

Example:

```bash
niric rollback 25
```

---

## Doctor

Diagnose problems.

```bash
niric doctor
```

Checks:

- Missing files
- Permissions
- Dependencies
- Niri availability
- Configuration paths

---

## Theme

Manage themes.

```bash
niric theme list
```

```bash
niric theme default
```

---

## Clean

Clean temporary cache.

```bash
niric clean
```

---

# Development Status

Current status:

```
Pre-development
```

Completed:

```
✓ Project concept

✓ Architecture design

✓ Technical documentation

✓ Development roadmap
```

Planned:

```
□ Core models

□ Scanner

□ Metadata system

□ Validator

□ Dependency resolver

□ Builder

□ History system

□ Rollback

□ Deployment

□ CLI

□ Watch mode

□ Stable release
```

---

# Documentation

## PROJECT.md

Technical project design.

Contains:

- Architecture
- Components
- Data flow
- Safety model
- Design decisions
- Version goals

---

## TASKS.md

Development roadmap.

Contains:

- Development phases
- Implementation tasks
- Progress tracking

---

# Design Philosophy

Niric follows these principles:

## Safety First

A broken configuration should never replace a working one.

---

## Deterministic Builds

The same source should always produce the same output.

---

## Separation of Responsibilities

Every component has one clear purpose.

---

## Source Files Are The Truth

Generated files should never be manually edited.

---

## Recovery Is Always Possible

Every successful state should be restorable.

---

# Future Ideas

Possible future improvements:

- Configuration diff
- Build comparison
- Better CLI interface
- Statistics
- GUI dashboard
- Remote backups
- Migration tools

These features are not required for the first stable release.

---

# Version Goals

## v0.1

Core functionality:

```
✓ Module loading

✓ Build generation

✓ Basic validation

✓ Deployment
```

---

## v0.2

Safety features:

```
✓ Build history

✓ Checksum

✓ Rollback

✓ Better errors
```

---

## v0.3

Developer experience:

```
✓ Watch mode

✓ Doctor command

✓ Better CLI
```

---

## v1.0

Stable release:

```
✓ Reliable build system

✓ Stable metadata format

✓ Complete documentation

✓ Test coverage

✓ Safe rollback

✓ Production usage
```

---

# Philosophy

> Configuration changes should be easy to make and safe to recover.

Niri provides the compositor.

Niric provides a better configuration workflow.

---

# License

This work is licensed under the [MIT License](LICENSE).