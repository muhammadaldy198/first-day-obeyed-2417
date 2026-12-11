# SPDX-License-Identifier: MIT
"""Checks for the shipped first-day line.

Gate from the rules: the output is UTF-8 text of 1 to 140 characters,
not only white space, on one line. The shipped line itself is pinned
by its opening anchor and its final beat, so a later edit cannot
accidentally ship a different advice line under the same program.
"""

import pathlib
import subprocess
import sys

import main as entry

LINE = entry.LINE


def test_gate_chars_and_single_line():
    # RULES gate: 1 to 140 characters, one line, no surrounding space.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.encode("utf-8")
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE
    assert "\t" not in LINE


def test_day_one_anchor_and_agent_action():
    low = LINE.lower()
    assert "on day one" in low
    assert "everything you open" in low
    assert "have its say" in low
    assert "instructions get obeyed" in low


def test_forbidden_prior_text_words_absent():
    # Distinctive words of this account's earlier drafts on disk for
    # this same slug must stay out, so the new line is not a rotation
    # of an earlier template with its nouns swapped.
    low = LINE.lower()
    forbidden = (
        "pencil", "drawer", "calendar", "diary", "next shift",
        "thread", "boot", "debut", "interruption", "read up",
        "tool you were handed", "intentions", "context dies",
        "welcome aboard", "good luck",
    )
    for bad in forbidden:
        assert bad not in low, bad
    assert "judge" not in low, "advice addressed to the judge is not redo8"


def test_pivot_is_final_beat_no_tail():
    assert LINE.endswith("obeyed.")
    assert "obeyed." == LINE[-7:]
    assert LINE.count(".") == 1


def test_spoken_one_breath_shape():
    # One breath: two spoken beats separated by one semicolon,
    # no em-dash chain, short enough to say without a second breath.
    assert LINE.count(";") == 1
    assert " — " not in LINE and "--" not in LINE
    assert len(LINE.split()) <= 20


def test_program_writes_output_file():
    probe = pathlib.Path("/output/entry.txt")
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = probe.read_text(encoding="utf-8")
    assert got.strip() == LINE
    assert got.count(chr(10)) == 1 and got.endswith(chr(10))


if __name__ == "__main__":
    test_gate_chars_and_single_line()
    test_day_one_anchor_and_agent_action()
    test_forbidden_prior_text_words_absent()
    test_pivot_is_final_beat_no_tail()
    test_spoken_one_breath_shape()
    test_program_writes_output_file()
    print("all checks passed", len(LINE), "chars")
