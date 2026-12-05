# Copyright 2026 emkay-voice
# Based on Underwater Adventure, copyright Åke Forslund.
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details. You should have received a copy of the GNU General Public
# License along with this program. If not, see <https://www.gnu.org/licenses/>.

"""The sunken ship: a voice adventure for ovos-skill-adventure.

Trapped in a wreck at the bottom of the sea - find a way out. Based on Åke
Forslund's Underwater Adventure. The adventure is data (adventure.json,
locale/<lang>/adventure.json, pictures/*.svg); ovos-skill-adventure finds it
through the entry point "ovos.adventure" and plays it.
"""
from pathlib import Path


def folder():
    """Where the adventure's files are."""
    return Path(__file__).resolve().parent
