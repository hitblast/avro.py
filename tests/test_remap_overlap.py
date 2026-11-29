# SPDX-License-Identifier: MIT OR Apache-2.0


# Import first-party Python modules.
import os
import sys

# Add support layer for accessing the primary package.
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir))
)

# Import local modules.
import pytest

import avro
from avro.core.config import AVRO_EXCEPTIONS


# A remapped word can contain another remapped word ("Driver" contains
# "Drive", "Gaming" contains "Game", and so on). The shorter word must not be
# replaced first, or the leftover fragment is parsed phonetically instead.
OVERLAPPING_WORDS = [
    ("Driver", "ড্রাইভার"),
    ("Database", "ডাটাবেস"),
    ("Gaming", "গেমিং"),
    ("AliExpress", "আলিএক্সপ্রেস"),
]


@pytest.mark.parametrize(("english", "bengali"), OVERLAPPING_WORDS)
def test_parse_overlapping_remapped_words(
    english: str, bengali: str
) -> None:
    """The longest matching exception wins when parsing English text."""

    assert avro.parse(english) == bengali
    assert avro.parse_iter([english]) == [bengali]


@pytest.mark.parametrize(("english", "bengali"), OVERLAPPING_WORDS)
def test_reverse_overlapping_remapped_words(
    english: str, bengali: str
) -> None:
    """The longest matching exception wins when reversing Bangla text."""

    assert avro.reverse(bengali) == english
    assert avro.reverse_iter([bengali]) == [english]


def test_all_remapped_words_round_trip() -> None:
    """Every configured exception survives both directions of conversion."""

    for bengali, english in AVRO_EXCEPTIONS.items():
        assert avro.parse(english) == bengali
        assert avro.reverse(bengali) == english
