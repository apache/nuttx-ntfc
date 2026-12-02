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

"""Device whose console is the stdin/stdout of a host command."""

from ntfc.log.logger import logger

from .host import DeviceHost


class DeviceCommand(DeviceHost):
    """Console command device.

    The board is reset and powered off with the ``reboot`` and ``poweroff``
    system commands, as for a serial device. Stopping only ends the console
    command, the board is never powered off.
    """

    def _start_impl(self) -> None:
        """Reset the board if possible, then wait for its prompt."""
        if self._conf.reboot:
            self._system_cmd(self._conf.reboot)
        self.host_open([f"{self._conf.exec_path} {self._conf.exec_args}"])

    def _stop_impl(self) -> None:
        """End the console command."""
        if self._child and self._child.isalive():
            self._kill_process_group(self._child)
        self._child = None

    def _poweroff_impl(self) -> bool:
        """Hardware poweroff: run the poweroff command from config."""
        if not self._conf.poweroff:
            return False
        logger.info("poweroff core")
        self._system_cmd(self._conf.poweroff)
        return True

    def _reboot_impl(self, timeout: int = 1) -> bool:
        """Hardware reboot: run the reboot command and reopen the console.

        A new console also clears the crash state of the previous run.
        """
        del timeout
        if not self._conf.reboot:
            return False
        logger.info("reboot core")
        self._system_cmd(self._conf.reboot)
        return bool(self._dev_reopen())

    @property
    def name(self) -> str:
        """Get device name."""
        return "command"
