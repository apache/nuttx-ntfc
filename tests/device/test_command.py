############################################################################
# SPDX-License-Identifier: Apache-2.0
#
# Licensed to the Apache Software Foundation (ASF) under one or more
# contributor license agreements.  See the NOTICE file distributed with
# this work for additional information regarding copyright ownership.  The
# ASF licenses this file to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance with the
# License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.  See the
# License for the specific language governing permissions and limitations
# under the License.
#
############################################################################

from ntfc.coreconfig import CoreConfig
from ntfc.device.command import DeviceCommand
from ntfc.device.getdev import get_device

# a console that answers every line with the prompt
CONSOLE = """-c 'while read line; do printf "nsh> "; done'"""


def _conf(**extra):
    cfg = {
        "name": "t",
        "device": "command",
        "exec_path": "sh",
        "exec_args": CONSOLE,
        "boot_timeout": 5,
    }
    cfg.update(extra)
    return CoreConfig(cfg)


def test_device_command_no_system_commands():
    dev = get_device(_conf())
    assert isinstance(dev, DeviceCommand)
    assert dev.name == "command"
    assert dev._reboot_impl() is False
    assert dev._poweroff_impl() is False

    dev.start()
    assert dev.notalive is False
    dev.stop()
    assert dev.notalive is True
    dev.stop()


def test_device_command(tmp_path):
    log = tmp_path / "log"
    dev = get_device(
        _conf(
            reboot=f"sh -c 'echo reboot >> {log}'",
            poweroff=f"sh -c 'echo poweroff >> {log}'",
        )
    )

    dev.start()
    console = dev._child
    assert dev.reboot() is True
    assert dev._child is not console
    assert dev.poweroff() is True
    dev.stop()

    # stop never powers the board off
    assert log.read_text().split() == ["reboot", "reboot", "poweroff"]
