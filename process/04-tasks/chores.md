# Chores

Simple bug fixes and refactors — no spec/behavior change, no feature/task pair.
Each entry is one line, flipped to `[x]` when applied. Still gets a test.

- [ ] Remove duplicate `intent.*` CLI commands (`intent.stop`, `intent.explore`,
      `intent.describe_scene`, `intent.count_objects`, `intent.list_objects`) —
      `scene.*` already covers the same actions via the same `BEHAVIOR_COMMANDS`
      targets. Keep `scene.*` as the sole spelling; delete the `intent.*` entries
      from `BEHAVIOR_COMMANDS`/`BEHAVIOR_COMMAND_DESCRIPTIONS` in
      `command_dispatcher.py`, and delete the now-fully-unreachable
      `RobotController.publish_intent_stop/explore/describe_scene/count_objects`
      methods (never called by any `CommandDef` today). Test: dispatching
      `"intent stop"` returns `Unknown command: intent.stop`; `scene.describe`/
      `scene.count`/`scene.objects` still dispatch successfully.
- [ ] Give `scene.describe`/`scene.count`/`scene.objects` real `CommandDef`
      parameter lists instead of the empty-`parameters=[]` placeholder used for
      the `BEHAVIOR_COMMANDS` bypass, so `scene.count <object_type>` actually
      forwards its argument as an intent slot instead of silently dropping it.
      Test: dispatch `"scene count trash"` and assert the published intent's
      slots include `object_type: "trash"`.
- [ ] Stop `config.set` swallowing numeric `0`/`1` as booleans. Root cause:
      `command_dispatcher.parse_value()` treats `"1"`/`"0"` as boolean
      true/false (matching `("true","yes","1")`/`("false","no","0")`) before
      the value ever reaches `ConfigManager`, which has its own — correct —
      numeric detection that never gets a chance to run. Narrow
      `parse_value()`'s boolean check to `true`/`false`/`yes`/`no` only,
      dropping `1`/`0` from it (the very next branch already handles numeric
      strings). Test: `config set count 1` stores integer `1`, not boolean
      `True`; `config set flag yes` still stores boolean `True`.
- [x] Move the control config from `~/.control/config.yaml` to
      `~/.dome/config/control.yaml`. Updated the default path in
      `simple_cli.py` and `behavior_manager_node.py`, the four hardcoded
      test paths (`test_f02_cleanup.py`, `test_launch_commands.py`,
      `test_robot_controller_launch.py`, `test_script_commands.py`), the
      example `config/control-config.yaml` and `config/mapper_params_online_async.yaml`
      map path, and `process/01-literate/14-simple_cli.md`. Test: existing suite
      exercises the default path computation; full suite passes locally with
      a real `~/.dome/config/control.yaml` in place (copied from
      `dome-docker/runtime-data/control/config.yaml`).
- [x] Drop the `CONTROL_CONFIG` env var override — config path is now fixed
      at `~/.dome/config/control.yaml` (no more per-invocation override).
      Removed the `os.environ.get("CONTROL_CONFIG", ...)` calls in
      `simple_cli.py` and `behavior_manager_node.py`; removed
      `TestT02ConfigPath` from `test_f02_cleanup.py` (it tested the env-var
      override we removed) and the matching lookup in
      `test_robot_controller_launch.py`. Test: new
      `test_config_path_is_fixed_under_dome_config` in
      `test_simple_cli_formatting.py` asserts `CONTROL_CONFIG` no longer
      appears in `SimpleCLI.__init__`'s source and the fixed path segments do.
- [ ] `README.md`'s "Available Commands" section and `docs/_index.txt` are
      stale and inaccurate against the actual command registry (documents a
      `--flag`/`-m` option syntax that doesn't exist, several commands that
      don't exist, and abbreviations that aren't in `ABBREV_TO_FULL`). Replace
      both with a short pointer to `process/02-doc/cli-reference.md` (the
      registry-verified reference) rather than hand-maintained prose that will
      drift again. No test — documentation only.
- [x] Delete `config/mapper_params_online_async.yaml` and
      `config/mapper_params_online_async_default_from_pacakge.yaml`. Nothing
      loads either (searched every repo in `src/`, 2026-11-17); they predate
      dome_nav owning SLAM, and dome_nav's own params are being redone under
      its I13. No test — the files had no users.
- [x] Make `ruff check` / `ruff format --check` pass: add `ruff.toml` (same as dome_mission), autofix + reformat, narrow `except Exception` in `process_api.py` to the real errors, split `_capture_output` so its log file uses `with`, drop `list_topics`' redundant catch-all, `noqa` the two real boundaries (dispatcher, describe_scene future).
- [x] Sync `.claude/` from the canonical `~/j3/.claude` kit (2026-11-22), and
      move `01-literate/`–`05-issues/` under `process/` to match the kit and
      the sibling repos. Adapted `uv run` to plain `ruff` / `python3 -m pytest`
      (no `uv` on the robot), filled `settings.json` `autoMode`, rewrote
      `CLAUDE.md` from the new template, re-pointed all doc cross-references
      (including two in `dome_vision`). No test — config/docs only; 217 tests
      still pass.
- [x] Restructure `process/02-doc/current.md` to the new kit format: only
      `## Open`, opening with `### Pick up here (YYYY-MM-DD)`, within ~8 KB /
      150 lines; move "What Is Built" to `notes.md`. Until then the
      SessionStart hook prints nothing. Done 2026-11-22: What Is Built,
      config, lint and commands moved to `notes.md`; stale UPS-direct-read
      note there fixed for F20.
- [ ] Add a `Makefile` with `make help` as default target — the synced style
      guide now makes one a MUST for every project.
- [ ] Migrate the telemetry CSV writer (`telemetryDDMMYY.csv`) to the DOME telemetry convention: `~/.dome/telemetry/<source>-<YYYY-MM-DD>[-N].jsonl`, JSON lines with `source`, `event`, `stamp`, `ts` (see dome_nav `process/02-doc/notes.md`, *Telemetry convention*, F38).
- [x] `Announcement.msg` moved to the new `dome_voice_msgs` package (dome_nav F38 TF38.6, 2026-11-24): `announcement_contract.py` imports it from there; `msg/Announcement.msg` removed; docs updated. Topic type is now `dome_voice_msgs/msg/Announcement`. 217/217 pass.
- [x] The CLI (`ros2 run dome_control run`) published `/cmd_vel` directly, past dome2's `twist_mux` and its master stop: no launch remap reaches it (dome2 F14, 2026-12-05). `movement_api.py` and `spin_survey_node.py` now publish `/cmd_vel_control` themselves; `robot.launch.py`'s remap removed. Test: `test_cmd_vel_topic.py`. 220/220 pass. On the robot (plain build, 2026-12-05): the CLI drives through `/cmd_vel_control` into twist_mux, and does not move while the page is stopped.
