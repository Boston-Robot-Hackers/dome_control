#!/usr/bin/env python3
# test_cmd_vel_topic — dome_control drives on /cmd_vel_control, never /cmd_vel
# Author: Pito Salas and Claude Code
# Version: 2
# Created: 2026-12-05
# Updated: 2026-12-05
# Open Source Under MIT license
"""Check that no dome_control source publishes the plain /cmd_vel.

dome2's twist_mux is the only publisher of /cmd_vel, so the map page's master
stop can block every source (dome2 F14). The interactive CLI once kept
publishing /cmd_vel because no launch remap reached it; this test catches a
publisher on /cmd_vel coming back.
"""

import re
from pathlib import Path

PACKAGE_DIR = Path(__file__).parent.parent / "dome_control"
DRIVE_TOPIC = "/cmd_vel_control"
PLAIN_CMD_VEL = re.compile(r"""["']/?cmd_vel["']""")


def publisher_sources() -> list[Path]:
    """Return the package's .py files that create a Twist publisher."""
    return [
        path
        for path in sorted(PACKAGE_DIR.rglob("*.py"))
        if "create_publisher(Twist" in path.read_text()
    ]


def test_twist_publishers_exist():
    names = {path.name for path in publisher_sources()}
    assert {"movement_api.py", "spin_survey_node.py"} <= names


def test_no_source_names_plain_cmd_vel():
    offenders = [
        str(path.relative_to(PACKAGE_DIR))
        for path in sorted(PACKAGE_DIR.rglob("*.py"))
        if PLAIN_CMD_VEL.search(path.read_text())
    ]
    assert offenders == []


def test_twist_publishers_use_drive_topic():
    for path in publisher_sources():
        assert f'"{DRIVE_TOPIC}"' in path.read_text(), path.name
