# Smart City Issue Reporting System
## Project Description

This project is a **Smart City Issue Reporting System** developed using Flask.
It allows citizens to report infrastructure-related issues such as potholes, garbage overflow, water leakage, and streetlight failures.

The system stores the issue details, generates a **reference ID**, and confirms successful submission.

## Objective

* Allow citizens to report infrastructure issues
* Store issue details securely
* Generate a unique reference ID
* Confirm successful submission
* Demonstrate a smart city digital solution

## Technologies Used

* Python
* Flask
* HTML
* CSS
* SQLite
* VS Code

## Project Structure

```
smartcity/
│
├── app.py
├── README.md
├── database.db
└── templates/
    └── index.html
```
## Features Implemented

* Issue reporting form
* Location selection (City, Area, Street)
* Issue type selection
* Reference ID generation
* Data storage using SQLite
* Confirmation message after submission
* Email confirmation (simulated)

## Email Confirmation

Email functionality is implemented using SMTP logic.
For project demonstration, email confirmation is **simulated**, and a success message with reference ID is displayed.
Note: Email delivery is simulated due to security restrictions in local environments.

## How to Run the Project

1. Open the project folder in VS Code
2. Run the command:

   ```
   python app.py
   ```
3. Open browser and go to:


   http://127.0.0.1:5000

## Output

* Issue submission form
* Successful submission page
* Reference ID generated
* Email confirmation simulated

## Conclusion

This project successfully demonstrates a **Citizen Issue Reporting System** for smart cities.
It fulfills all the requirements mentioned in the problem statement.

## Developed By

*PANASA RAJINI*
23JN1A4331
B.Tech – Computer Science (AI)

