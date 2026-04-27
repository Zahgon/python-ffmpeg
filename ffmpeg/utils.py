from __future__ import annotations

import io
import re
import subprocess
import sys
from datetime import timedelta
from typing import IO, Any, Iterable

from ffmpeg import types


def parse_time(time: str) -> timedelta:
    pass

# https://github.com/FFmpeg/FFmpeg/blob/d38bf5e08e768722096723b5c8781cd2eb18d070/fftools/ffmpeg.c#L618C53-L618C56
def parse_size(item: str) -> int:
    pass

def is_windows() -> bool:
    pass


def create_subprocess(*args: Any, **kwargs: Any) -> subprocess.Popen:
    # On Windows, CREATE_NEW_PROCESS_GROUP flag is required to use CTRL_BREAK_EVENT signal,
    # which is required to gracefully terminate the FFmpeg process.
    # Reference: https://docs.python.org/3/library/subprocess.html#subprocess.Popen.send_signal
    pass


def ensure_io(stream: types.Stream) -> IO[bytes]:
    pass


def read_stream(stream: IO[bytes], size: int = -1) -> Iterable[bytes]:
    pass


def readlines(stream: IO[bytes]) -> Iterable[bytes]:
    pass
