.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara982 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara982 demo

grafico:
	./bin/ara982 grafico assets/grafico.svg

serve:
	./bin/ara982 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara982 grafico /tmp/ara982-grafico-check.svg
	diff assets/grafico.svg /tmp/ara982-grafico-check.svg
	./bin/ara982 demo > /dev/null
	./bin/ara982 cenario exemplo/cenario.json > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
