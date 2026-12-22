"""Keep the README and docs/ examples honest: every command must parse, and both languages must agree."""
import re
import shlex
from pathlib import Path

import pytest

from yk2eagle import cli

ROOT = Path(__file__).resolve().parent.parent
# (English page, Chinese page): the README and every page in docs/.
PAIRS = [
    (page, page[:-len('.md')] + '.TW.md')
    for page in ['README.md'] + sorted('docs/' + path.name for path in (ROOT / 'docs').glob('*.md'))
    if not page.endswith('.TW.md')
]
PAGES = [page for pair in PAIRS for page in pair]
WITH_COMMANDS = {'README.md', 'README.TW.md', 'docs/usage.md', 'docs/usage.TW.md'}
COMMAND = 'yande-and-konachan-to-eagle'


def blocks(page, language):
    return re.findall(rf'```{language}\n(.*?)```', (ROOT / page).read_text(encoding='utf-8'), re.S)


def commands(page):
    return [line for block in blocks(page, 'bash') for line in block.splitlines() if line.startswith(COMMAND)]


@pytest.mark.parametrize('page', PAGES)
def test_every_command_uses_real_options(page):
    assert commands(page) or page not in WITH_COMMANDS
    for command in commands(page):
        cli.build_parser().parse_args(shlex.split(command)[1:])  # exits with code 2 on an unknown option


@pytest.mark.parametrize('english, chinese', PAIRS)
def test_both_languages_show_the_same_commands_and_python_example(english, chinese):
    assert commands(english) == commands(chinese)
    assert blocks(english, 'python') == blocks(chinese, 'python')


@pytest.mark.parametrize('page', PAGES)
def test_the_python_example_compiles(page):
    for block in blocks(page, 'python'):
        compile(block, page, 'exec')


def test_there_is_a_python_example():
    assert any(blocks(page, 'python') for page in PAGES)
