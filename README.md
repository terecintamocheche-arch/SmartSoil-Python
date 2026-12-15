# SmartSoil – Soil Moisture Monitoring System

## 1. Project Description

SmartSoil is a Python-based soil moisture monitoring system developed for Galana-Kulalu Farm in Kenya.

The system helps monitor soil moisture levels and provides irrigation recommendations based on the selected crop, soil type and their corresponding moisture threshold.

It uses predefined soil moisture threshold data and allows users to record and manage soil moisture readings.

## 2. Problem Statement

Proper soil moisture management is important for crop growth. Insufficient soil moisture can affect crop development, while unnecessary irrigation can lead to inefficient water use.

SmartSoil addresses this problem by providing a simple system for recording soil moisture readings and comparing them with predefined crop and soil-specific thresholds.

## 3. Project Objectives

- To record soil moisture readings for Galana-Kulalu Farm.
- To store and manage soil moisture records.
- To manage different crops and soil types.
- To associate crops with suitable soil types and their moisture thresholds.
- To provide irrigation recommendations based on soil moisture readings.
- To store application data using JSON files.

## 4. Main Features

- Add soil moisture readings.
- View recorded soil moisture readings.
- Update existing readings.
- Delete readings.
- View available crops.
- View available soil types.
- Generate irrigation recommendations.
- Save and retrieve readings using JSON files.

## 5. Object-Oriented Programming Concepts

The project applies the following OOP concepts:

### Encapsulation

Private attributes and properties are used to control access to object data. Setters also provide validation.

### Inheritance

The SoilReading class inherits from the Measurement class. This allows it to reuse the date-recording functionality.

### One-to-Many Relationship

One Farm instance can contain many SoilReading instances. Each soil reading belongs to the farm.

### Many-to-Many Relationship

A crop can be associated with many soil types, and a soil type can be associated with many crops.

The Threshold class acts as the association class connecting each crop and soil type while storing their moisture parameters.

The relationships are established by passing object instances rather than using IDs.

## 6. Technologies Used

- Python
- Object-Oriented Programming
- JSON for data storage
- Pipenv for environment and dependency management

## 7. Project Structure
SmartSoil-Python/
│
├── models/
│   ├── farm.py
│   ├── crop.py
│   ├── soil_type.py
│   ├── threshold.py
│   ├── measurement.py
│   └── soil_reading.py
│
├── services/
│   ├── data_manager.py
│   ├── smartsoil_service.py
│   └── recommendation_service.py
│
├── data/
│   ├── thresholds.json
│   └── readings.json
│
├── cli.py
├── main.py
├── README.md
├── Pipfile
└── Pipfile.lock


## 8. Data Storage

SmartSoil uses JSON files to store application data.

- thresholds.json contains predefined soil moisture threshold records.
- readings.json stores soil moisture readings entered through the application.

The application loads the threshold records when it starts and saves new or updated readings.


## 9. Application Scope

SmartSoil is designed specifically for Galana-Kulalu Farm.

It focuses on soil moisture monitoring and irrigation recommendations using predefined crop and soil-specific moisture thresholds.

The application is a command-line-based Python project.

## 10. Author

Developed by Terecinta Mocheche Manyi.