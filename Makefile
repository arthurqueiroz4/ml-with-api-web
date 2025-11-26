PYTHON := python3
PIP := pip
APP_DIR := app
DATA_DIR := $(APP_DIR)/data
MODEL_DIR := $(APP_DIR)/model

.PHONY: help install generate_data train run clean

help:
	@echo "Available commands:"
	@echo "  install        - Install dependencies"
	@echo "  generate_data  - Generate simulated dataset"
	@echo "  train          - Train the logistic regression model"
	@echo "  run            - Run the FastAPI application"
	@echo "  clean          - Remove pycache and temporary files"

install:
	$(PIP) install -r requirements.txt

generate_data:
	@echo "Generating dataset..."
	$(PYTHON) scripts/generate_data.py

train:
	@echo "Training model..."
	$(PYTHON) train_model.py

run:
	@echo "Starting API..."
	uvicorn app.main:app --reload

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

