# Cyber Incident Data Cleaning and Analysis

## Project Overview

This is a beginner Python data cleaning and analysis project using a cyber security incident dataset.

The project loads a messy CSV file, checks for missing values and duplicate records, cleans the data, saves a cleaned dataset and creates simple charts to support analysis.

## Why I Built This Project

I built this project as part of my software engineering portfolio while studying HND Digital Technologies Cyber Security.

The aim was to practise Python data handling with Pandas while using a cyber security related dataset.

## Dataset

The dataset contains sample cyber security incidents, including:

- Incident ID
- Incident Type
- Severity
- Status
- Days To Resolve

The original dataset was intentionally messy and included missing values, duplicate records and inconsistent capitalisation.

## Features

- Loads a CSV dataset
- Checks dataset information
- Checks missing values
- Checks duplicate rows
- Removes duplicate records
- Standardises text formatting
- Fills missing values
- Saves a cleaned CSV file
- Counts incidents by type
- Counts incidents by severity
- Creates bar charts for analysis

## Technologies Used

- Python
- Pandas
- Matplotlib
- Visual Studio Code
- GitHub

## Files Included

- `cyber_data_cleaning.py` - main Python script
- `Data/cyber_incidents.csv` - original messy dataset
- `Data/cleaned_cyber_incidents.csv` - cleaned dataset
- `Charts/incident_type_chart.png` - incident type chart
- `Charts/severity_chart.png` - severity chart
- `Screenshots/` - project evidence screenshots

## Example Outputs

The project creates:

- a cleaned cyber incident dataset
- a chart showing the number of incidents by type
- a chart showing the number of incidents by severity
- terminal output showing missing values and duplicate rows before and after cleaning

## What I Learned

From this project, I learned how to:

- Load CSV files with Pandas
- Inspect a dataset
- Identify missing values
- Identify duplicate rows
- Clean text data
- Fill missing values
- Save a cleaned dataset
- Count values in a column
- Create simple charts with Matplotlib
- Connect data analysis with cyber security incident information

## Future Improvements

In the future, this project could be improved by:

- Using a larger real-world cyber security dataset
- Adding more charts
- Calculating average days to resolve by incident type
- Creating a dashboard
- Exporting a full analysis report
- Turning the analysis into a web dashboard