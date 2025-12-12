#!/bin/bash

echo "========================================"
echo " AZ-900 Mock Test Platform"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "Parsing questions data..."
python3 parse_questions.py

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to parse questions"
    exit 1
fi

echo ""
echo "========================================"
echo "Starting AZ-900 Mock Test Platform..."
echo "The app will open in your browser"
echo "Press Ctrl+C to stop the server"
echo "========================================"
echo ""

streamlit run app.py
