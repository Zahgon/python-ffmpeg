from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Iterable, Optional, Union

from ffmpeg import types
from ffmpeg.file import InputFile, OutputFile


def _unpack_options(options: dict[str, Optional[types.Option]]) -> Iterable[Option]:
    pass


@dataclass(frozen=True)
class Option:
    key: str
    value: Optional[types.Option] = None

    def build(self) -> Iterable[str]:
        pass


class Options:
    def __init__(self):
        self._global_options: list[Option] = []
        self._input_files: list[InputFile] = []
        self._output_files: list[OutputFile] = []

    def option(self, key: str, value: Optional[types.Option] = None):
        pass

    def input(
        self,
        url: Union[str, os.PathLike],
        options: Optional[dict[str, Optional[types.Option]]] = None,
        **kwargs: Optional[types.Option],
    ):
        pass

    def output(
        self,
        url: Union[str, os.PathLike],
        options: Optional[dict[str, Optional[types.Option]]] = None,
        **kwargs: Optional[types.Option],
    ):
        pass

    def build(self) -> Iterable[str]:
        pass
