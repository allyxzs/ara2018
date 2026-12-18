.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2018 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2018 demo
grafico:
	./bin/ara2018 grafico assets/grafico.svg
serve:
	./bin/ara2018 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2018 grafico /tmp/ara2018-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2018-grafico-check.svg
	./bin/ara2018 demo > /dev/null
	./bin/ara2018 plan exemplo/items.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
