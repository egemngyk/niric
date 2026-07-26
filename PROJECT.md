# Niri Builder

> Modern, modular and safe configuration build system for the Niri Wayland compositor.

---

# Overview

Niri Builder is a standalone build system that transforms a modular project
structure into a single valid Niri configuration.

Instead of editing one huge `config.kdl` file, users organize their
configuration into independent modules.

The builder validates every module, resolves dependencies, generates a final
configuration, stores build history, supports rollback, automatically deploys
the generated configuration and reloads Niri.

The project is designed to be:

- Safe
- Predictable
- Modular
- Extensible
- Fast
- Developer Friendly

The entire build pipeline guarantees that a broken configuration can never
replace the currently working one.

---

# Why

Managing a single configuration file becomes difficult as the configuration
grows.

Typical problems include:

- Thousands of lines
- Duplicate bindings
- Unknown ordering
- Hard to navigate
- Hard to maintain
- Impossible to rollback
- No validation
- No history
- Difficult collaboration

Niri Builder solves these issues by introducing a modular architecture while
remaining fully compatible with Niri.

---

# Design Philosophy

The project follows several fundamental principles.

## Safety First

The currently running configuration must never be replaced unless the new build
is completely valid.

Invalid builds are discarded.

Deployment never happens after validation errors.

---

## Deterministic Builds

Running the builder twice with identical input must always generate identical
output.

No randomness.

No hidden state.

No environment dependent ordering.

---

## Immutable Build History

Every successful build becomes immutable.

Past builds are never modified.

Rollback simply changes which build is active.

---

## Separation of Responsibilities

Every component has one responsibility.

Examples:

Scanner
    finds files

Validator
    validates

Builder
    builds

Writer
    writes

Deployer
    deploys

ReloadManager
    reloads

Logger
    logs

Watcher
    watches

No component should perform multiple unrelated jobs.

---

## Modular Configuration

Every logical section lives inside its own module.

Example:

Outputs

Input

Animations

Window Rules

Startup

Environment

Variables

Instead of one 3000-line file, every concern becomes isolated.

---

## Developer Experience

The project is designed for developers.

Goals:

Easy to debug

Easy to extend

Easy to maintain

Easy to contribute

Predictable architecture

Simple codebase

---

# Features

Current planned features include:

✔ Modular configuration

✔ Automatic build

✔ Automatic validation

✔ Dependency resolver

✔ Duplicate detection

✔ Automatic deployment

✔ Automatic reload

✔ Watch mode

✔ Theme support

✔ Build history

✔ Rollback

✔ Checksum optimization

✔ Logging

✔ Build cache

✔ CLI

✔ Notifications

✔ Backup management

✔ Safe deployment

✔ Active build tracking

✔ Build metadata

✔ Dry run mode

✔ Validation mode

✔ Doctor mode

✔ Statistics

✔ Future plugin system

---

# Project Goals

Primary goals

- Eliminate giant configuration files.
- Prevent invalid deployments.
- Provide instant feedback.
- Improve maintainability.
- Enable configuration history.
- Support future extensions.

Secondary goals

- Excellent documentation.
- Simple architecture.
- High performance.
- Minimal dependencies.
- Cross-platform build logic where possible.

---

# Non Goals

This project does NOT attempt to:

Replace Niri.

Modify Niri.

Patch Niri.

Become another compositor.

Generate graphical interfaces.

Manage desktop applications.

Replace package managers.

Replace systemd.

It is only a configuration build system.

---

# High Level Workflow

Source Modules

↓

Scanner

↓

Validator

↓

Dependency Resolver

↓

Builder

↓

Checksum

↓

Output

↓

History

↓

Deploy

↓

Reload

↓

Notification

---

# Project Structure

```
niric/                    ← Python project root

├── niric.py              ← CLI entry point
├── pyproject.toml
├── .python-version
├── .venv/
│
├── src/                  ← Engine source code
│   ├── __init__.py
│   ├── core/
│   │   ├── scanner.py
│   │   ├── validator.py
│   │   ├── dependency.py
│   │   ├── builder.py
│   │   ├── checksum.py
│   │   ├── writer.py
│   │   ├── deployment.py
│   │   ├── reload.py
│   │   ├── history.py
│   │   ├── logger.py
│   │   ├── config.py
│   │   ├── theme.py
│   │   ├── state.py
│   │   ├── notifications.py
│   │   └── utils.py
│   └── models/
│       ├── result.py
│       ├── context.py
│       ├── module.py
│       └── build.py
│
├── sandbox/              ← Local test workspace
│
├── README.md
├── PROJECT.md
├── TASKS.md
└── LICENSE
```

---

# Output Directory

The output directory stores every generated build.

Example

output/

active.kdl

build-000001.kdl

build-000002.kdl

build-000003.kdl

history.json

Only one build is active.

Older builds remain available for rollback.

---

# Cache Directory

The cache directory stores runtime information.

Example

cache/

build.log

checksum

state.json

temp.kdl

The cache may be deleted without losing project data.

# Architecture

The project follows a layered architecture.

No component should directly access unrelated components.

Every layer communicates only through well-defined interfaces.

```
              CLI
               │
               ▼
           niric.py
               │
      ┌────────┴────────┐
      ▼                 ▼
   Watcher          Manual Build
                       │
                       ▼
                    Scanner
                       │
                       ▼
                   Validator
                       │
                       ▼
              DependencyResolver
                       │
                       ▼
                    Builder
                       │
                       ▼
                    Writer
                       │
                       ▼
                 GitManager          ← commit snapshot
                       │
                       ▼
               DeploymentManager
                       │
                       ▼
                 ReloadManager
                       │
                       ▼
                    Logger
```

---

# Directory Structure

```
niric/

niric.py

PROJECT.md
TASKS.md
README.md
LICENSE

src/
  core/
  models/

sandbox/
```

---

# Root Directory

The root directory contains only entry points and documentation.

```
niric.py
```

Main executable.

Responsible for:

- CLI
- Build execution
- Command routing

---

```
niric/watcher.py
```

Starts the filesystem watcher.

Never performs build logic itself.

Its only responsibility is:

```
filesystem event

↓

niric/generate.py build
```

---

PROJECT.md

Complete architecture documentation.

---

TASKS.md

Complete roadmap.

---

README.md

User documentation.

---

LICENSE

Project license.

---

# Core Directory

The core directory contains every internal subsystem.

No user configuration should ever exist inside this directory.

```
src/core/

scanner.py

validator.py

dependency.py

builder.py

writer.py

git.py

deployment.py

reload.py

theme.py

logger.py

config.py

notifications.py

utils.py
```

---

# scanner.py

Purpose

Discover every source file.

Responsibilities

- scan modules
- scan binds
- scan themes
- ignore temporary files
- ignore hidden files
- ignore disabled files
- read metadata

Output

```
BuildContext.files
```

Scanner never validates.

Scanner never builds.

Scanner never deploys.

---

# validator.py

Purpose

Ensure build safety.

Checks

Missing modules

Missing dependencies

Circular dependencies

Duplicate names

Duplicate bindings

Duplicate variables

Empty files

Invalid metadata

Broken theme

Unknown module

Unreadable files

Output

```
ValidationResult
```

Validation errors stop the build immediately.

---

# dependency.py

Purpose

Resolve module ordering.

Input

```
Module A

requires B

requires C
```

Output

```
B

↓

C

↓

A
```

Algorithm

Topological Sort

Detect

Circular dependency

Missing dependency

Duplicate module names

---

# builder.py

Purpose

Generate final configuration.

Input

Ordered module list.

Process

Read

↓

Merge

↓

Insert headers

↓

Insert separators

↓

Insert theme

↓

Append binds

↓

Append footer

↓

Return string

Builder never writes files.

Builder never reloads Niri.

Builder only generates text.

---

# git.py

Purpose

Manage workspace version control.

The user's workspace must be a git repository.

Git is used as the history, rollback, and change detection system.

Responsibilities

```
Commit snapshot after successful build

↓

Store build message (from CLI or auto-generated)

↓

Provide rollback via git checkout

↓

Provide history via git log

↓

Detect changes via git diff
```

Change detection

If git diff shows no changes since last commit

Skip build.

Rollback

```
niric rollback <commit>

↓

git checkout <commit> -- output.kdl

↓

DeploymentManager

↓

ReloadManager
```

---

# writer.py

Purpose

Write generated configuration.

Responsibilities

Write output build to workspace

Update active symlink or file

Writer never reloads Niri.

Writer never commits to git.

---

# deployment.py

Purpose

Deploy active configuration.

Workflow

```
output/active.kdl

↓

copy

↓

~/.config/niri/config.kdl
```

Deployment happens only after successful validation.

---

# reload.py

Purpose

Reload Niri.

Responsibilities

Execute

```
niri msg reload
```

Capture

stdout

stderr

exit code

Return result.

---

# git.py (rollback)

Rollback is handled entirely through git.

```
niric rollback <commit-hash>

niric rollback HEAD~1

niric rollback HEAD~3
```

History is readable through git log.

```
niric history

↓

git log --oneline
```

No custom history file is maintained.

---

# logger.py

Purpose

Central logging.

Every subsystem writes logs only through Logger.

Supported levels

INFO

WARNING

ERROR

DEBUG

Output

Console

↓

build.log

Future

JSON logs

Colored output

---

# notifications.py

Purpose

Desktop notifications.

Success

Failure

Rollback

Validation errors

Future

Progress notifications.

---

# config.py

Contains project configuration.

Example

Theme

Output path

Deployment path

Reload command

Notification settings

Watch settings

Auto-commit message format

Nothing inside this file should require code modifications elsewhere.

---

# theme.py

Responsible for theme discovery.

Tasks

Locate active theme.

Validate existence.

Load theme.

Pass theme to Builder.

Theme never modifies files.

---

# Git as State

Runtime state is derived from git.

Current active build → git HEAD

Last successful build → last commit

Changes since last build → git diff

No separate state file is needed.

---

# utils.py

Contains reusable helper functions.

Examples

Read file

Write file

Hash

Timestamp

Create directory

Normalize path

Atomic copy

Safe delete

JSON helper

No project logic should exist here.

---

# Data Model

The builder operates around one object.

```
BuildContext
```

Example

```
BuildContext

modules

binds

theme

history

checksum

output

errors

warnings
```

Every subsystem receives BuildContext.

Every subsystem updates BuildContext.

This avoids global variables.

---

# Pipeline

```
Scanner

↓

Validator

↓

Dependency Resolver

↓

Builder

↓

Checksum

↓

Writer

↓

History

↓

Deployment

↓

Reload

↓

Notification

↓

Finish
```

Every stage must succeed before the next stage begins.

A failed stage immediately aborts the pipeline.

No partial deployment is allowed.

---

# Error Strategy

Every subsystem returns a Result object.

Never terminate using exit() inside library code.

Example

```
Result

success

message

errors

warnings

payload
```

Only niric/generate.py decides whether the application exits.

This keeps every component reusable and testable.

# Metadata System

Every configurable source file may define metadata.

Metadata is stored using comments.

Metadata is never included in the generated output.

Metadata exists only for the Builder.

Example

```kdl
// @name layout
// @require variables
// @require outputs
// @optional animations
// @enabled true

layout {
    ...
}
```

Metadata is always placed at the beginning of the file.

The scanner only reads the metadata block.

The remaining file is ignored until build time.

---

# Supported Metadata

Current metadata

```
@name
```

Unique module identifier.

Example

```
// @name input
```

Rules

- Required
- Must be unique
- Case insensitive
- Spaces are not allowed

---

```
@require
```

Defines a mandatory dependency.

Example

```
// @require variables
```

Multiple requires are allowed.

```
// @require variables
// @require outputs
// @require layout
```

If one dependency is missing

Build fails.

---

```
@optional
```

Optional dependency.

Example

```
// @optional animations
```

If found

Load normally.

If missing

Continue build.

---

```
@enabled
```

Allows disabling modules.

Example

```
// @enabled false
```

Disabled modules are ignored.

Disabled modules never participate in dependency resolution.

---

Future metadata

```
@author

@version

@description

@experimental

@deprecated

@platform

@feature

@license

@warning
```

These are informational only.

---

# Scanner

The scanner performs two passes.

Pass 1

Read metadata.

Pass 2

Read full file only after dependency order has been resolved.

This significantly reduces unnecessary file parsing.

---

# Module Discovery

Scanner searches

```
modules/

↓

*.kdl
```

Hidden files are ignored.

Temporary files are ignored.

Disabled files are ignored.

Unknown file types are ignored.

---

# Bind Discovery

Scanner searches

```
binds/

↓

*.kdl
```

Bind files do not require metadata.

They are ordered automatically.

Default order

Alphabetical.

Future versions may support metadata.

---

# Theme Discovery

Themes exist inside

```
themes/
```

Current theme

```
default.kdl
```

Future

```
gruvbox.kdl

catppuccin.kdl

nord.kdl
```

Only one theme may be active.

---

# Dependency Graph

Example

```
variables

↓

outputs

↓

layout

↓

animations

↓

startup
```

Internally represented as

```
variables

↓

layout

↓

animations
```

Every module becomes a node.

Every require becomes an edge.

---

# Dependency Resolver

The resolver receives

```
Scanner Output
```

Produces

```
Ordered Module List
```

Algorithm

Topological Sort

Requirements

Stable ordering

Deterministic

Cycle detection

Missing dependency detection

Duplicate module detection

---

# Circular Dependency

Invalid

```
A

↓

B

↓

C

↓

A
```

Result

```
ERROR

Circular dependency detected

A

↓

B

↓

C

↓

A
```

Build stops.

---

# Missing Dependency

Module

```
layout
```

Requires

```
variables
```

Variables module missing.

Result

```
ERROR

Required module

variables

not found.
```

Build stops.

---

# Duplicate Module

```
input.kdl

↓

@name input
```

Another file

```
foo.kdl

↓

@name input
```

Result

```
Duplicate module

input
```

Build stops.

---

# Build IDs

Every successful build receives a unique ID.

Format

```
000001

000002

000003
```

IDs never decrease.

Rollback never changes IDs.

Deleted builds never reuse IDs.

---

# Output Directory

```
output/

active.kdl

build-000001.kdl

build-000002.kdl

build-000003.kdl

history.json
```

Every build is immutable.

Never overwrite previous builds.

---

# Active Build

The active build always represents the currently deployed configuration.

Recommended implementation

```
active.kdl

↓

symbolic link

↓

build-000015.kdl
```

Alternative

Regular file copy.

Both implementations are valid.

---

# History

history.json

Stores metadata.

Example

```json
{
    "next_build": 17,
    "active": 16,
    "builds": [
        {
            "id": 15,
            "theme": "default",
            "timestamp": "...",
            "checksum": "...",
            "status": "success"
        },
        {
            "id": 16,
            "theme": "gruvbox",
            "timestamp": "...",
            "checksum": "...",
            "status": "success"
        }
    ]
}
```

History is append-only.

Entries are never modified.

Only active changes.

---

# State

Unlike history

State stores temporary runtime information.

Example

state.json

```json
{
    "building": false,
    "last_reload": "...",
    "last_validation": "...",
    "last_error": null,
    "watch_mode": true
}
```

State may safely be deleted.

History must never be deleted automatically.

---

# Checksum

Purpose

Prevent unnecessary rebuilds.

Workflow

```
Generated Output

↓

SHA256

↓

Compare

↓

Changed?

↓

No

↓

Skip

↓

Yes

↓

Continue
```

The checksum always represents the generated configuration.

Never hash source files independently.

Only the final build matters.

---

# Atomic Build

A build must never directly replace the current configuration.

Instead

```
Builder

↓

Temporary Output

↓

Validation

↓

Checksum

↓

History

↓

Output Build

↓

Active Build

↓

Deployment

↓

Reload
```

Every step must succeed before the next begins.

---

# Atomic Deployment

Deployment never copies directly from Builder.

Instead

```
Builder

↓

output/build-000021.kdl

↓

active.kdl

↓

~/.config/niri/config.kdl
```

If deployment fails

Current configuration remains unchanged.

---

# Rollback

Rollback never rebuilds.

Rollback simply changes

```
active.kdl

↓

Older Build
```

Then

Deploy

↓

Reload

This makes rollback almost instantaneous.

---

# Build Lifecycle

Source

↓

Metadata Scan

↓

Dependency Resolution

↓

Validation

↓

Build

↓

Checksum

↓

History

↓

Output

↓

Deploy

↓

Reload

↓

Notification

↓

Done

---

# Failure Policy

At every stage

Failure immediately aborts the pipeline.

No deployment.

No reload.

No active build change.

No history modification.

The last known working configuration always remains active.

This is the most important guarantee provided by the Builder.

# Core API Design

The Builder is designed around explicit objects.

Every subsystem communicates using shared models.

No subsystem should directly manipulate another subsystem's internals.

Communication happens only through public interfaces.

---

# BuildContext

BuildContext is the central object of the application.

Every subsystem receives the same BuildContext instance.

Example

BuildContext

↓

Scanner

↓

Validator

↓

DependencyResolver

↓

Builder

↓

Writer

↓

Deployment

↓

Reload

↓

Logger

The BuildContext owns all runtime information.

Suggested fields

```
project_root

modules

binds

theme

metadata

ordered_modules

generated_text

generated_checksum

current_checksum

output_build

active_build

history

state

errors

warnings

notifications
```

BuildContext should never contain implementation logic.

It is only a data container.

---

# Result Object

Every subsystem returns Result.

Never return True/False.

Never raise expected runtime exceptions.

Result

```
success

message

payload

warnings

errors

duration
```

Example

```
Validator

↓

Result

success=True

warnings=1

errors=0
```

---

# BuildManager

The BuildManager orchestrates the complete pipeline.

Responsibilities

Execute pipeline

Abort on failures

Measure execution time

Collect statistics

Trigger notifications

The BuildManager contains almost no business logic.

It simply coordinates the other systems.

Workflow

```
scan()

↓

validate()

↓

resolve()

↓

build()

↓

checksum()

↓

write()

↓

history()

↓

deploy()

↓

reload()
```

---

# Scanner API

Public methods

```
scan_modules()

scan_binds()

scan_themes()

scan_metadata()

scan_all()
```

Scanner should never build.

Scanner should never validate.

---

# Validator API

```
validate_metadata()

validate_modules()

validate_dependencies()

validate_duplicates()

validate_variables()

validate_binds()

validate_theme()

validate_all()
```

Validation order matters.

Stop immediately after critical errors.

---

# DependencyResolver API

```
build_graph()

topological_sort()

detect_cycles()

resolve()

visualize_graph()
```

Future

Export Graphviz.

---

# Builder API

```
read_modules()

append_header()

append_modules()

append_theme()

append_binds()

append_footer()

build()
```

Output

String.

Nothing else.

---

# Writer API

```
write_temp()

write_output()

update_active()

update_checksum()

cleanup()

write()
```

Writer owns every filesystem write.

---

# Deployment API

```
deploy()

verify()

restore_previous()
```

Deployment must support rollback.

Deployment must never overwrite without verification.

---

# Reload API

```
reload()

check_connection()

wait()

verify_reload()
```

Future

Support reload retries.

---

# History API

```
create_entry()

set_active()

list()

find()

rollback()

cleanup()
```

History is append-only.

---

# Theme API

```
list()

load()

validate()

activate()
```

---

# Notification API

```
success()

failure()

warning()

rollback()

validation_error()
```

Backend should be replaceable.

Future

notify-send

Desktop Portal

Dunst

SwayNC

---

# Logger API

```
info()

debug()

warning()

error()

critical()
```

Future

JSON output

Colored logs

File rotation

---

# Checksum API

```
calculate()

compare()

save()

load()
```

The checksum manager knows nothing about builds.

Only hashes.

---

# State API

```
load()

save()

reset()

update()
```

---

# Utility API

```
read_file()

write_file()

atomic_copy()

mkdir()

hash()

timestamp()

json_load()

json_save()

normalize_path()
```

Utilities contain zero business logic.

---

# CLI

Primary commands

```
build

watch

reload

validate

doctor

rollback

history

clean

theme

list

stats
```

---

# build

Runs complete build pipeline.

Equivalent

```
niric/generate.py build
```

---

# watch

Starts watchdog.

```
niric/generate.py watch
```

Automatically rebuilds on changes.

---

# validate

Validation only.

No build.

No deployment.

```
niric/generate.py validate
```

---

# reload

Reload active configuration.

No build.

```
niric/generate.py reload
```

---

# rollback

Rollback active configuration.

```
niric/generate.py rollback 15
```

---

# history

List previous builds.

```
niric/generate.py history
```

---

# doctor

Project diagnostics.

Checks

Missing modules

Broken metadata

Unknown theme

Duplicate bindings

Missing folders

Permissions

Checksum mismatch

---

# clean

Deletes cache only.

Never deletes history.

Never deletes output.

---

# theme

Examples

```
niric/generate.py theme list

niric/generate.py theme default

niric/generate.py theme nord
```

---

# list

Displays

Modules

Themes

Binds

Dependencies

Statistics

---

# stats

Displays

Build count

Average build time

Fastest build

Largest build

Current theme

Current checksum

Output size

---

# Exit Codes

0

Success

1

Validation failed

2

Scanner failed

3

Dependency failed

4

Builder failed

5

Writer failed

6

Deployment failed

7

Reload failed

8

Internal error

9

Unknown command

These codes make scripting much easier.

---

# Logging Format

Every log entry uses the same format.

```
[TIME]

[LEVEL]

[MODULE]

MESSAGE
```

Example

```
2026-07-25 19:20:11

INFO

Builder

Generated build 000145
```

---

# Notification Rules

Success

Only after successful deployment.

Validation Error

Only once per build.

Reload Error

Always notify.

Rollback

Always notify.

---

# Performance Goals

Cold build

< 100 ms

Hot build

< 20 ms

Reload

< 50 ms

Dependency resolution

O(V+E)

Checksum

SHA256

Memory

Less than 50 MB

---

# Future Plugin System

Plugins will extend the Builder.

Plugins never modify core files.

Possible hooks

Before Scan

After Scan

Before Validation

After Validation

Before Build

After Build

Before Deploy

After Deploy

Before Reload

After Reload

Plugins receive BuildContext.

Plugins return Result.

Plugins are fully isolated.

Core should continue working if plugins are disabled.

# Development Model

Niric is designed as a long-running development tool.

The project is not only a configuration generator.

It is a configuration management system.

The development model focuses on:

- Predictability
- Safety
- Debuggability
- Extensibility
- Maintainability

---

# Source of Truth

The source files are always the source of truth.

The generated configuration is never edited manually.

Source:

```
modules/

binds/

themes/
```

Generated:

```
output/
```

Deployed:

```
~/.config/niri/config.kdl
```

The direction is always:

```
SOURCE

↓

BUILD

↓

OUTPUT

↓

DEPLOYMENT
```

Never reverse.

---

# File Ownership

Every directory has a responsibility.

## modules/

Contains main Niri configuration modules.

Examples:

```
environment.kdl

outputs.kdl

input.kdl

layout.kdl

animations.kdl

window-rules.kdl

startup.kdl
```

A module should represent one logical feature.

Bad:

```
everything.kdl
```

Good:

```
layout.kdl

animations.kdl
```

---

# binds/

Contains keyboard and mouse bindings.

Example:

```
binds/

apps.kdl

windows.kdl

media.kdl

workspaces.kdl
```

Bindings are separated because they change frequently.

---

# themes/

Contains visual configuration.

Examples:

```
default.kdl

catppuccin.kdl

gruvbox.kdl
```

Themes should not contain logic.

Themes only define appearance.

---

# scripts/

Contains external helper scripts.

Examples:

```
wallpaper.sh

screenshot.sh

monitor.sh
```

Scripts are executed by Niri.

Niric only manages them.

---

# output/

Contains generated builds.

Example:

```
output/

active.kdl

build-000001.kdl

build-000002.kdl

history.json
```

Rules:

- Never manually edit.
- Never delete active build.
- Never modify old builds.

---

# cache/

Temporary runtime data.

Example:

```
cache/

checksum

state.json

build.log

temp/
```

Cache can be deleted safely.

---

# Build Modes

Niric supports multiple execution modes.

---

# Normal Build

Command:

```
niric build
```

Full pipeline.

```
Scan

↓

Validate

↓

Resolve

↓

Build

↓

Checksum

↓

Write

↓

Deploy

↓

Reload
```

---

# Dry Run

Command:

```
niric build --dry-run
```

Purpose:

Preview changes without modifying anything.

Does:

- Scan
- Validate
- Build
- Show differences

Does not:

- Write files
- Deploy
- Reload

---

# Validation Mode

Command:

```
niric validate
```

Only checks correctness.

No build output.

No deployment.

---

# Watch Mode

Command:

```
niric watch
```

Runs filesystem monitoring.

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

# Doctor Mode

Command:

```
niric doctor
```

Performs system diagnostics.

Checks:

Project structure

Permissions

Missing folders

Broken dependencies

Invalid metadata

Niri availability

Config path

Reload command

---

# Rollback Mode

Command:

```
niric rollback <id>
```

Example:

```
niric rollback 25
```

Process:

```
Find build-000025.kdl

↓

Set active build

↓

Deploy

↓

Reload
```

Rollback never rebuilds.

---

# Safety Guarantees

Niric guarantees:

## No broken deployment

Invalid builds never become active.

---

## No accidental overwrite

Old builds are immutable.

---

## No unnecessary reload

Checksum prevents duplicate reloads.

---

## Recoverability

Every successful build can be restored.

---

# Atomic Operations

Every important operation must be atomic.

Example:

Bad:

```
copy new config

↓

validation
```

If validation fails, system is broken.

---

Correct:

```
generate temporary file

↓

validate

↓

move into output

↓

deploy

```

---

# Difference Detection

Niric should provide human readable changes.

Example:

```
Changed:

layout.gaps

old:

8

new:

12
```

Future:

```
niric diff 15 16
```

Compare two builds.

---

# Build Information

Every build stores metadata.

Example:

```
Build ID:

000152


Created:

2026-07-25 20:00


Theme:

default


Checksum:

xxxxxxxx


Status:

success


Duration:

82ms
```

---

# Error Handling Philosophy

Errors should be:

- Clear
- Actionable
- Specific

Bad:

```
Error
```

Good:

```
Dependency error:

Module "animations"

requires:

"layout"

but layout module was not found.
```

---

# Debugging

Every operation should be traceable.

Example:

```
niric build --verbose
```

Output:

```
[Scanner]

Found 14 modules


[Validator]

No errors


[Resolver]

Order calculated


[Builder]

Generated 421 lines


[Deployment]

Success
```

---

# Testing Strategy

The project should include tests.

Required tests:

## Scanner Tests

Verify:

- File discovery
- Metadata reading
- Disabled modules

---

## Validator Tests

Verify:

- Missing dependencies
- Duplicate modules
- Invalid metadata

---

## Resolver Tests

Verify:

- Correct ordering
- Circular dependency detection

---

## Builder Tests

Verify:

- Correct output generation
- Header/footer generation

---

## Rollback Tests

Verify:

- Old builds restore correctly

---

# Coding Principles

The codebase follows:

## Single Responsibility

One class/function has one purpose.

---

## Explicit over Magic

Avoid hidden behavior.

Prefer:

```
config.py

```

over:

```
hardcoded values everywhere
```

---

## Fail Fast

Detect problems early.

A broken build should stop immediately.

---

## Minimal Dependencies

Prefer Python standard library.

External dependencies must have a strong reason.

---

# Future Improvements

Possible future features:

```
Configuration diff

Build profiles

Multiple compositor support

Remote backup

Encrypted history

GUI dashboard

Web interface

Statistics database

Automatic migration tools
```

These features are not required for the first stable release.

---

# First Stable Release Definition

Niric v1.0 is considered complete when:

```
✓ Modular config works

✓ Dependency resolver works

✓ Validation works

✓ Build history works

✓ Rollback works

✓ Watch mode works

✓ Safe deployment works

✓ Documentation exists

✓ Tests exist
```

The goal is not to create the biggest system.

The goal is to create a reliable system that solves the configuration management problem correctly.

# Security and Safety Model

Niric manages a critical user configuration file.

A wrong deployment can break the desktop environment.

Therefore safety is one of the highest priorities.

The system follows a defensive design.

---

# Safety Principles

Niric follows these rules:

1. Never destroy a working configuration.

2. Never deploy unvalidated output.

3. Never modify source files.

4. Never remove historical builds automatically without policy.

5. Always keep a recovery path.

---

# Source Protection

Source directories are considered user-owned.

Protected directories:

```
modules/

binds/

themes/

scripts/
```

Niric may:

- Read files
- Analyze metadata
- Generate output

Niric must never:

- Modify source files
- Rename source files
- Delete source files

---

# Generated File Protection

Generated files are managed by Niric.

Managed directories:

```
output/

cache/
```

Users may inspect them.

However manual modification is discouraged.

Reason:

Generated files can be overwritten during the next build.

---

# Deployment Safety

The deployment process must be atomic.

Deployment flow:

```
Build generated

↓

Validation completed

↓

Build stored

↓

Active build updated

↓

Temporary deployment created

↓

Configuration copied

↓

Verification

↓

Reload
```

If any step fails:

```
STOP

↓

Keep previous configuration

↓

Report error
```

---

# Configuration Verification

After deployment Niric verifies:

- File exists
- File is readable
- File size is valid
- Checksum matches deployed build

Example:

```
Expected checksum:

abc123


Actual checksum:

abc123


Status:

OK
```

---

# Permission Handling

Niric should check required permissions before starting.

Required:

Read access:

```
project directory
```

Write access:

```
output/

cache/
```

Write access:

```
~/.config/niri/
```

Execute access:

```
niri command
```

---

# Permission Error Example

Bad:

```
Permission denied
```

Good:

```
Deployment failed.

Cannot write:

~/.config/niri/config.kdl

Check file permissions.
```

---

# Backup Policy

Every successful build creates a recovery point.

Example:

```
output/

build-000100.kdl

build-000101.kdl

build-000102.kdl
```

These files are never changed.

---

# Backup Cleanup

Old builds may be removed according to policy.

Example:

Configuration:

```
MAX_BUILDS=100
```

When limit is exceeded:

```
build-000001

↓

removed
```

Rules:

Never remove active build.

Never remove newest builds.

Never remove builds marked as protected.

---

# Protected Builds

Users may protect important configurations.

Example:

```
build-000050.kdl
```

marked:

```
protected=true
```

Cleanup cannot remove it.

---

# Recovery System

Recovery is based on immutable builds.

Example:

Current:

```
build-000120.kdl
```

Broken.

Previous:

```
build-000119.kdl
```

Recovery:

```
niric rollback 119
```

Result:

```
active.kdl

↓

build-000119.kdl


deploy


reload
```

---

# Failure Scenarios

## Invalid Metadata

Example:

```
@require
```

without a module.

Result:

```
Validation failed.

Invalid metadata syntax.
```

No deployment.

---

## Missing Dependency

Example:

```
animations

requires

layout
```

but:

```
layout.kdl
```

does not exist.

Result:

```
Dependency resolution failed.
```

---

## Circular Dependency

Example:

```
A

requires B


B

requires A
```

Result:

```
Circular dependency detected.
```

---

## Build Failure

Example:

Builder cannot generate output.

Result:

```
Build aborted.

Previous configuration remains active.
```

---

## Deployment Failure

Example:

Cannot write config file.

Result:

```
Deployment failed.

Active build unchanged.
```

---

## Reload Failure

Example:

Niri does not reload.

Result:

```
Configuration deployed.

Reload failed.

Manual restart may be required.
```

Important:

Deployment state and reload state are separate.

---

# Logging Model

Every important action is logged.

Example:

```
2026-07-25 20:30:10

INFO

Scanner

Found 18 modules


2026-07-25 20:30:11

INFO

Builder

Created build-000021


2026-07-25 20:30:12

INFO

Deployment

Configuration deployed
```

---

# Log Categories

Scanner

Validation

Resolver

Builder

Writer

Deployment

Reload

History

CLI

Watcher

System

---

# User Workflow Example

Complete daily workflow:

User edits:

```
modules/layout.kdl
```

↓

Watcher detects change.

↓

Niric starts.

↓

Scanner finds files.

↓

Validator checks metadata.

↓

Resolver calculates order.

↓

Builder creates configuration.

↓

Checksum compared.

↓

New build created.

```
output/build-000250.kdl
```

↓

History updated.

↓

active.kdl updated.

↓

Configuration deployed.

↓

Niri reloads.

↓

Notification:

```
Niric:

Build 000250 activated successfully.
```

---

# Manual Workflow Example

User wants to test:

```
niric validate
```

Checks everything.

Then:

```
niric build --dry-run
```

Reviews output.

Then:

```
niric build
```

Applies changes.

---

# Development Environment

Recommended development setup:

Python:

```
Python 3.12+
```

Tools:

```
ruff

black

pytest
```

Optional:

```
mypy
```

---

# Repository Layout

Final repository:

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
├── TASKS.md
└── LICENSE
```

---

# Design Summary

Niric is not a simple text generator.

It is a configuration lifecycle manager.

The complete lifecycle is:

```
Create

↓

Organize

↓

Validate

↓

Resolve

↓

Build

↓

Store

↓

Deploy

↓

Monitor

↓

Recover
```

The system is designed so that experimentation is safe.

Users can freely modify their configuration because every successful state is preserved and every failed state is rejected before reaching the system.

# Design Decisions

This section explains why Niric was designed this way.

The goal is not only to describe what the system does,
but also why specific architectural choices were made.

---

# Why Not Simple Include System?

A simple approach would be:

```
file1.kdl

+

file2.kdl

+

file3.kdl

=

config.kdl
```

This approach is easy but has problems.

Problems:

- No dependency management
- No validation
- No ordering guarantees
- No duplicate detection
- No recovery system

Niric does not only combine files.

It understands relationships between files.

---

# Why Dependency Resolution?

Configuration files often depend on each other.

Example:

```
animations

requires

layout
```

Without dependency resolution:

```
Wrong order

↓

Invalid configuration
```

With dependency resolution:

```
Detect dependency

↓

Calculate correct order

↓

Build safely
```

The order is generated automatically.

Users do not need to manually manage file order.

---

# Why Immutable Builds?

Many configuration systems overwrite the current file.

Problem:

```
New config

↓

Old config deleted

↓

New config broken
```

Recovery becomes difficult.

Niric uses immutable builds.

Example:

```
build-000001.kdl

build-000002.kdl

build-000003.kdl
```

Every successful state remains available.

---

# Why Active Build Tracking?

The active configuration is not just a file.

It is a known state.

Example:

```
active.kdl

↓

build-000150.kdl
```

This provides:

- Current state visibility
- Easy rollback
- Clear history
- Better debugging

---

# Why Separate Output and Cache?

These directories have different purposes.

Output:

```
Permanent generated builds
```

Cache:

```
Temporary runtime data
```

Separating them prevents accidental deletion of important builds.

---

# Why BuildContext?

Without a shared context:

```
Scanner

↓

global variables

↓

Builder

↓

hidden state
```

becomes difficult to maintain.

BuildContext provides:

- Explicit data flow
- Easier testing
- Easier debugging
- Less hidden behavior

---

# Why Result Objects?

Instead of:

```
return True

return False
```

Niric uses:

```
Result
```

because failures need information.

Example:

Bad:

```
Build failed
```

Good:

```
Build failed

Module:

animations

Reason:

Missing dependency:

layout
```

---

# Why Separate Deployment?

Building and deploying are different operations.

A generated file is not automatically trusted.

Pipeline:

```
Generate

↓

Validate

↓

Store

↓

Deploy
```

This separation prevents accidental system changes.

---

# Why Minimal Dependencies?

Niric manages a critical system configuration.

Every dependency adds:

- Installation requirements
- Security surface
- Compatibility problems

The project prefers:

Python standard library

over unnecessary external packages.

---

# Why CLI First?

Configuration management is naturally terminal based.

CLI provides:

- Automation
- Scripts
- Server compatibility
- Fast workflow

GUI may exist later, but it is not required.

---

# Why Watch Mode Is Separate?

The watcher is intentionally isolated.

Reason:

Build logic should not depend on filesystem events.

Architecture:

```
Watcher

↓

Build Command
```

This allows:

- Manual builds
- CI usage
- Testing
- Other triggers

---

# Why Not Plugin System Initially?

Plugins add complexity.

A plugin system requires:

- API stability
- Version management
- Security rules
- Documentation

The core system must become stable first.

Future extensibility remains possible.

---

# Version Strategy

Niric follows semantic versioning.

Format:

```
MAJOR.MINOR.PATCH
```

Example:

```
1.0.0
```

---

# Version Meaning

Major

Breaking changes.

Example:

```
Metadata format changed.
```

---

Minor

New features.

Example:

```
New CLI command added.
```

---

Patch

Bug fixes.

Example:

```
Fixed rollback error.
```

---

# v0.1 Goal

First usable version.

Includes:

```
✓ Module loading

✓ Build generation

✓ Basic validation

✓ Output creation

✓ Deployment

✓ Reload
```

---

# v0.2 Goal

Safety improvements.

Includes:

```
✓ Build history

✓ Checksum

✓ Rollback

✓ Better errors

✓ Logging
```

---

# v0.3 Goal

Developer experience.

Includes:

```
✓ Watch mode

✓ Doctor command

✓ Better CLI

✓ Statistics
```

---

# v1.0 Goal

Stable release.

Requirements:

```
✓ Complete documentation

✓ Test coverage

✓ Reliable rollback

✓ Stable metadata format

✓ Stable CLI

✓ Safe deployment

✓ No known critical bugs
```

---

# Project Philosophy

Niric follows this principle:

> Configuration should be easy to experiment with and safe to recover.

A user should be able to modify their desktop environment freely without fear of losing a working setup.

---

# Final Architecture

Complete system:

```
              User

               │

               ▼

             CLI

               │

               ▼

          BuildManager

               │

 ┌─────────────┼─────────────┐

 ▼             ▼             ▼

Scanner    Validator    Resolver

               │

               ▼

            Builder

               │

               ▼

          Output Manager

               │

               ▼

          History System

               │

               ▼

          Deployment

               │

               ▼

             Niri

               │

               ▼

            Reload
```

---

# Final Statement

Niric transforms Niri configuration management from manual file editing into a controlled build process.

The system provides:

- Organization
- Safety
- History
- Recovery
- Automation
- Confidence

The objective is not to replace Niri.

The objective is to make configuring Niri a better engineering experience.

---

# End of PROJECT.md