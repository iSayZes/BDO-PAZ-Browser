"""One app window per Windows user: a second start brings the open window to the front.

The app holds a named mutex while it runs, which Windows releases when the
process ends, a crash included. Two windows would overwrite each other's
settings, and other programs could reach the map API of only one of them
(`app_dirs.server_info_file`). Commands on the command line don't take it.
"""

from __future__ import annotations

import logging
import sys
import time

MUTEX_NAME = "Local\\BDO-PAZ-Browser-window"
WINDOW_TITLE = "BDO PAZ Browser"
# Class prefix of pywebview's windows, so another program's window with the same title is left alone.
_WINDOW_CLASS_PREFIX = "WindowsForms10."
# How long a start waits for an app that is still closing, or has no window yet.
_WAIT_S = 10.0
# A restart: the old app closes its window first and can still be finishing a background job.
_RESTART_WAIT_S = 30.0
_POLL_MS = 100


def claim_single_instance(is_restart: bool = False) -> bool:
    """True when this process may open the app window.

    False after bringing the open window to the front. With `is_restart` the
    old app is closing, so its window is not looked for until the wait is over.
    An app that keeps running without a window does not block the start.
    """
    if sys.platform != "win32":
        return True
    deadline = time.monotonic() + (_RESTART_WAIT_S if is_restart else _WAIT_S)
    while not _take_mutex(MUTEX_NAME, _POLL_MS):
        is_over = time.monotonic() >= deadline
        if (is_over or not is_restart) and _show_open_window():
            return False
        if is_over:
            logging.warning("Another copy of the app runs without a window, opening a new one")
            return True
    return True


if sys.platform == "win32":
    import ctypes
    from ctypes import wintypes

    _WAIT_OBJECT_0 = 0x0
    # The process that held the mutex ended without releasing it; it is ours now.
    _WAIT_ABANDONED = 0x80
    _SW_RESTORE = 9
    _CLASS_NAME_LENGTH = 256

    _kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
    _kernel32.CreateMutexW.restype = wintypes.HANDLE
    _kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    _kernel32.WaitForSingleObject.restype = wintypes.DWORD
    _kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    _user32 = ctypes.WinDLL("user32", use_last_error=True)
    _user32.FindWindowExW.argtypes = [wintypes.HWND, wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR]
    _user32.FindWindowExW.restype = wintypes.HWND
    _user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    _user32.IsWindowVisible.argtypes = [wintypes.HWND]
    _user32.IsIconic.argtypes = [wintypes.HWND]
    _user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    _user32.SetForegroundWindow.argtypes = [wintypes.HWND]

    def _take_mutex(name: str, wait_ms: int) -> bool:
        """Take the mutex `name` for the calling thread, waiting up to `wait_ms`.

        A taken mutex is held until the process ends, so its handle stays open.
        """
        handle = _kernel32.CreateMutexW(None, False, name)
        if not handle:
            # Not fatal: the app opens, only without the check.
            logging.warning("Could not create the mutex %s, error %d", name, ctypes.get_last_error())
            return True
        if _kernel32.WaitForSingleObject(handle, wait_ms) in (_WAIT_OBJECT_0, _WAIT_ABANDONED):
            return True
        _kernel32.CloseHandle(handle)
        return False

    def _show_open_window() -> bool:
        """Bring the app's window to the front, restored when minimized; False when there is none."""
        window = _find_app_window()
        if window is None:
            return False
        if _user32.IsIconic(window):
            _user32.ShowWindow(window, _SW_RESTORE)
        # Windows may only flash the taskbar button when this process is not in front.
        _user32.SetForegroundWindow(window)
        return True

    def _find_app_window() -> int | None:
        window = _user32.FindWindowExW(None, None, None, WINDOW_TITLE)
        while window:
            name = ctypes.create_unicode_buffer(_CLASS_NAME_LENGTH)
            _user32.GetClassNameW(window, name, _CLASS_NAME_LENGTH)
            if name.value.startswith(_WINDOW_CLASS_PREFIX) and _user32.IsWindowVisible(window):
                return window
            window = _user32.FindWindowExW(None, window, None, WINDOW_TITLE)
        return None
