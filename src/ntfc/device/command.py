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

"""Device reached through the stdin/stdout of a console command."""

import subprocess

from ntfc.log.logger import logger

from .host import DeviceHost


class DeviceCommand(DeviceHost):
    """Console command device; reboot and poweroff run system commands."""

    def _start_impl(self) -> None:
        cmd = self._conf.exec_path
        if self._conf.exec_args:
            cmd += " " + self._conf.exec_args
        self.host_open([cmd])
        if self._conf.reboot_on_start:
            self.reboot()

    def _run(self, cmd: str) -> bool:
        if not cmd:
            return False
        try:
            self._system_cmd(cmd)
        except (OSError, subprocess.CalledProcessError) as exc:
            logger.error(f"{cmd}: {exc}")
            return False
        return True

    def _reboot_impl(self, timeout: int) -> bool:
        del timeout
        return self._run(self._conf.reboot) and bool(self._dev_reopen())

    def _poweroff_impl(self) -> bool:
        return self._run(self._conf.poweroff)

    def _stop_impl(self) -> None:
        if self._child and self._child.isalive():
            self._kill_process_group(self._child)
        self._child = None

    @property
    def name(self) -> str:
        """Get device name."""
        return "command"
