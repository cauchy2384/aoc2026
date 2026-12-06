lint:
	uv run ruff check

DAYS := $(filter d%,$(MAKECMDGOALS))

test: lint
	uv run pytest -s $(if $(DAYS),$(patsubst d%,tests/test_d%.py,$(DAYS)))

new:
	@test -n "$(DAYS)" || { echo "usage: make new d<N> [d<M> ...]"; exit 1; }
	@for d in $(DAYS); do \
		mkdir -p src tests/test_$$d; \
		gen() { if [ -e "$$2" ]; then echo "skip   $$2 (exists)"; else sed "s/{{DAY}}/$$d/g" "$$1" > "$$2"; echo "create $$2"; fi; }; \
		gen templates/solution.py.tmpl src/$$d.py; \
		gen templates/test.py.tmpl tests/test_$$d.py; \
		gen /dev/null tests/test_$$d/p1_input.txt; \
		gen /dev/null tests/test_$$d/p1_example.txt; \
	done

.PHONY: lint test new $(DAYS)
$(DAYS):
	@true
