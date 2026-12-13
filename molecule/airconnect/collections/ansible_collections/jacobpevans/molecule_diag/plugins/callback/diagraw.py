# Temporary diagnostic stdout callback for the airconnect Molecule scenario.
#
# The CI job logs are not readable with this repo's token, and the runner only
# turns workflow commands (::warning:: / ::error::) into check-run annotations
# when they sit at the start of a line. The default stdout callback buries
# debug and failure messages inside JSON, so this callback prints them
# verbatim — one command line per message line — which the runner converts
# into annotations readable through the check-runs annotations API.
#
# Remove with the DIAG tasks in molecule/airconnect once the Molecule failure
# is root-caused.
from __future__ import annotations

from ansible.plugins.callback import CallbackBase


class CallbackModule(CallbackBase):
    """Print debug and failure messages at column zero as workflow commands."""

    CALLBACK_VERSION = 2.0
    CALLBACK_TYPE = "stdout"
    CALLBACK_NAME = "diagraw"
    CALLBACK_NEEDS_WHITELIST = False

    @staticmethod
    def _action(result):
        # Task actions arrive short ("debug") or fully qualified
        # ("ansible.builtin.debug") depending on how they were invoked.
        action = result._task.action or ""
        return action.rsplit(".", 1)[-1]

    def _emit(self, result, level):
        res = result._result
        if not isinstance(res, dict):
            return
        msg = res.get("msg")
        if msg is None:
            return
        for line in str(msg).splitlines() or [""]:
            print(f"{level}{line}", flush=True)

    def v2_runner_on_ok(self, result, **kwargs):
        if self._action(result) == "debug":
            self._emit(result, "::warning::")

    def v2_runner_on_failed(self, result, ignore_errors=False, **kwargs):
        if self._action(result) in ("debug", "fail", "assert"):
            self._emit(result, "::error::")