default: pylint pytest

pylint:
	find . -iname "*.py" -not -path "./tests/*" -not -path "./.venv/*" | xargs -n1 -I {}  pylint --output-format=colorized {}; true

pytest:
	PYTHONDONTWRITEBYTECODE=1 pytest -v --color=yes
