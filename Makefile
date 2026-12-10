install:
	pip install -r requirements.txt

run:
	python -m uvicorn app.main:app --reload

test:
	python -m pytest

seed:
	python -m scripts.seed_database