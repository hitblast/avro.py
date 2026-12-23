# SPDX-License-Identifier: MIT OR Apache-2.0


# Import first-party Python modules.
import threading

# Import local modules.
import pytest

import avro


def convert_in_time(words: list[str], seconds: float = 5) -> list[str]:
    """
    to_bijoy() for every word, failing instead of hanging.
    """

    results: list[str] = []
    thread = threading.Thread(
        target=lambda: results.extend(map(avro.to_bijoy, words)), daemon=True
    )
    thread.start()
    thread.join(seconds)
    assert not thread.is_alive(), f"stuck on {words[len(results)]}"
    assert len(results) == len(words), f"failed on {words[len(results)]}"
    return results


@pytest.mark.parametrize(
    ("bengali", "bijoy"),
    [
        ("কর্ম", "Kg©"),
        ("অর্ক", "AK©"),
        ("র্কা", "K©v"),
        ("কর্তা", "KZ©v"),
        # Reph goes after the whole cluster.
        ("মর্ত্য", "gZ¨©"),
        # A pre-kar goes in front of the cluster that carries the reph.
        ("বর্ষে", "e‡l©"),
        ("নির্দোষ", "wb‡`©vl"),
        ("দুর্যোগ", "`y‡h©vM"),
        # A reph that has been moved stays where it is.
        ("কর্মকর্তা", "Kg©KZ©v"),
        ("কার্যক্রম", "Kvh©µg"),
        # Two rephs next to each other both move.
        ("দুর্ধর্ষ", "`ya©l©"),
        # Nothing to move the reph over.
        ("র্ ", "©"),
    ],
)
def test_conversion_bijoy_reph(bengali: str, bijoy: str) -> None:
    """
    Reph is written after the consonant cluster that follows it.
    """

    assert convert_in_time([bengali]) == [bijoy]


@pytest.mark.parametrize(
    ("bengali", "bijoy"),
    [
        ("শক্তি", "kw³"),
        ("প্রেম", "‡c«g"),
        ("সর্বশ্রেষ্ঠ", "me©‡k«ô"),
        # A pre-kar with no consonant before it stays where it is.
        ("িক", "wK"),
    ],
)
def test_conversion_bijoy_pre_kar(bengali: str, bijoy: str) -> None:
    """
    A pre-kar is written in front of the whole conjunct.
    """

    assert avro.to_bijoy(bengali) == bijoy
