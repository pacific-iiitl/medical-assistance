# Medical Assistance App

![version](https://img.shields.io/badge/version-1.0-blue)

A Python Tkinter-based desktop application that provides real-time medical information by scraping medicine details from 1mg.com. It incorporates user registration, login authentication, and local SQLite database storage.

## Table of Contents

- [About The Project](#about-the-project)
- [Features](#features)
- [Technologies](#technologies)
- [Installation](#installation)
- [Usage](#usage)
- [Application Flow](#application-flow)
- [Future Enhancements](#future-enhancements)
- [Author](#author)
- [License](#license)

## About The Project

This GUI application allows users to register and log in securely and then search for medicines to get detailed information scraped live from 1mg.com. It combines a friendly user interface, local data storage, and web scraping, suitable for educational and demonstration purposes.

## Features

- User registration with email and password validation
- Secure login authentication
- SQLite database for storing user credentials
- Web scraping of medicine descriptions from 1mg.com
- Interactive navigation through multiple results within the app window

## Technologies

- Python 3
- Tkinter for GUI
- SQLite3 for the database
- Requests and BeautifulSoup4 for web scraping
- Regex for input validation

## Installation

1. Clone the repository:

2. Install dependencies:
pip install requests beautifulsoup4

3. Run the application:
python project.py


## Usage

- Start by registering a new user or logging in with existing credentials.
- Once logged in, enter the medicine name to search for.
- Browse through the fetched descriptions with the "Next" button.
- Close the app when finished.

## Application Flow

1. **Login Window**: User inputs username and password or navigates to registration.
2. **Registration Window**: User enters credentials with input checks (email format, password match).
3. **Main Window**: User inputs a medicine name to fetch details via web scraping.
4. **Results Window**: Displays descriptions one by one with navigation.

## Future Enhancements

- Add password hashing for encrypted credential storage
- Improve UI design for better user experience
- Implement error handling for network issues
- Enable saving favorite searches per user

## Author

Developed by Prashant Kushwaha  
This project serves as an educational tool demonstrating the integration of GUI, database, and web scraping in Python.


