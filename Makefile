load:
	python src/etl/loader.py

validate:
	python src/etl/validator.py

ratios:
	python src/ratios/financial_ratios.py

dashboard:
	streamlit run src/dashboard/app.py

clean:
	rm -rf __pycache__

test:
	python -m unittest discover tests