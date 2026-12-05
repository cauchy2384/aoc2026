lint:
	uv run ruff check

DAYS := $(filter d%,$(MAKECMDGOALS))

test: lint
	uv run pytest -s $(if $(DAYS),$(patsubst d%,tests/test_d%.py,$(DAYS)))

.PHONY: lint test $(DAYS)
$(DAYS):
	@true
