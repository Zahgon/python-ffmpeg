import asyncio
import io
import re
import subprocess
from typing import Any, AsyncIterable, Awaitable

from ffmpeg import types
from ffmpeg.utils import is_windows


def create_subprocess(*args: Any, **kwargs: Any) -> Awaitable[asyncio.subprocess.Process]:
    # On Windows, CREATE_NEW_PROCESS_GROUP flag is required to use CTRL_BREAK_EVENT signal,
    # which is required to gracefully terminate the FFmpeg process.
    # Reference: https://docs.python.org/3/library/asyncio-subprocess.html#asyncio.subprocess.Process.send_signal
    pass


def ensure_stream_reader(stream: types.AsyncStream) -> asyncio.StreamReader:
    pass


async def read_stream(stream: asyncio.StreamReader, size: int = -1) -> AsyncIterable[bytes]:
    pass


async def readlines(stream: asyncio.StreamReader) -> AsyncIterable[bytes]:
    pass
