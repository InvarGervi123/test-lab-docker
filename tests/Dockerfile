
FROM python:3.11-slim
WORKDIR /tests
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY wait_for_api.py test_api_e2e.py ./
CMD ["bash", "-lc", "python wait_for_api.py && pytest -q"]
