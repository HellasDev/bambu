.PHONY: generate validate test check clean

generate:
	python3 scripts/generate.py

validate:
	python3 scripts/validate.py

test:
	python3 -m unittest discover -s tests -v

check: validate
	python3 scripts/generate.py --check
	python3 -m unittest discover -s tests

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
