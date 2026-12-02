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

import subprocess
from unittest.mock import MagicMock, patch

from ntfc.device.command import DeviceCommand


def _dev(**kw):
    with patch("ntfc.coreconfig.CoreConfig") as mockdevice:
        conf = mockdevice.return_value
    conf.os = "nuttx"
    conf.read_poll_interval = 0.1
    conf.line_buffered = False
    conf.exec_cwd = None
    conf.exec_path = "console"
    conf.exec_args = "board"
    conf.reboot = ""
    conf.poweroff = ""
    conf.reboot_on_start = False
    for k, v in kw.items():
        setattr(conf, k, v)
    dev = DeviceCommand(conf)
    dev.ran = []
    dev._system_cmd = dev.ran.append
    return dev


def test_command_start():
    dev = _dev(exec_args="")
    dev.host_open = MagicMock()
    dev.start()
    dev.host_open.assert_called_once_with(["console"])
    assert dev.name == "command"
    assert dev.ran == []


def test_command_start_reboot_on_start():
    dev = _dev(reboot="reset", reboot_on_start=True)
    dev.host_open = MagicMock()
    dev._dev_reopen = MagicMock()
    dev._wait_for_boot = MagicMock(return_value=True)
    dev.start()
    dev.host_open.assert_called_once_with(["console board"])
    assert dev.ran == ["reset"]
    dev._dev_reopen.assert_called_once()


def test_command_reboot_poweroff():
    dev = _dev(reboot="reset", poweroff="off")
    dev._dev_reopen = MagicMock(return_value=MagicMock())
    assert dev._reboot_impl(1) is True
    assert dev._poweroff_impl() is True
    assert dev.ran == ["reset", "off"]
    dev._dev_reopen.return_value = None
    assert dev._reboot_impl(1) is False
    assert _dev()._reboot_impl(1) is False
    assert _dev()._poweroff_impl() is False


def test_command_reboot_failure():
    dev = _dev(reboot="reset")
    dev._system_cmd = MagicMock(
        side_effect=subprocess.CalledProcessError(1, "reset")
    )
    dev._dev_reopen = MagicMock()
    assert dev._reboot_impl(1) is False
    dev._dev_reopen.assert_not_called()


def test_command_stop():
    dev = _dev()
    child = MagicMock()
    dev._child = child
    dev._kill_process_group = MagicMock()
    dev.stop()
    dev._kill_process_group.assert_called_once_with(child)
    assert dev._child is None
    assert dev.ran == []
    child.isalive.return_value = False
    dev._child = child
    dev.stop()
    dev._kill_process_group.assert_called_once()
