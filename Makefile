.PHONY: install test lint readme-sync demo clean

install:  ## install with dev tooling
	pip install -e ".[dev]"

test:  ## run the test suite
	python -m pytest

lint:  ## lint with ruff
	ruff check .

readme-sync:  ## fail if README.md and README.zh-CN.md drift apart
	python scripts/check_readme_sync.py

demo:  ## print a small sample to the terminal
	python -m zh_mockdata --rows 5 --seed 42 --fields name,gender,phone,id_card,bank_card,uscc

clean:  ## remove caches
	rm -rf .pytest_cache .ruff_cache src/*.egg-info
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
