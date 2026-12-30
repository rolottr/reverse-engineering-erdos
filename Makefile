PYTHON ?= $(shell command -v python3.13 || command -v python3.12 || command -v python3.11 || command -v python3.10 || echo python3)
export PYTHONDONTWRITEBYTECODE = 1

.PHONY: test test-lean check-hygiene check check-python

test: check-python
	"$(PYTHON)" -m unittest discover -s tests -v

test-lean: check-python
	LEAN_NUM_THREADS=1 "$(PYTHON)" tests/lean_integration.py -v

check-hygiene: check-python
	"$(PYTHON)" tools/release_check.py --repo .

check: test check-hygiene

check-python:
	@"$(PYTHON)" -c 'import sys; sys.exit(sys.version_info < (3, 10))' || { \
		echo 'Python 3.10 or later is required. Set PYTHON to a supported interpreter, e.g. make test PYTHON=python3.13' >&2; \
		exit 1; \
	}
