# Text-to-SQL-Gemini-LangChain-MySQL

### Overview
This project **BMW Sales Data Explorer** is a Natural Language to SQL system that allows users to query a BMW sales dataset using plain English questions. The main technologies used to create this system are **Google Gemini**, **LangChain**, **MySQL** database and **Streamlit**.

---

## Dataset
**File:** `BMW_sales_data.csv`  
**Source:** [BMW Worldwide Sales Records (2010–2024) – Kaggle](https://www.kaggle.com/datasets/ahmadrazakashif/bmw-worldwide-sales-records-20102024)

This dataset provides detailed sales information for BMW vehicles between **2010 and 2024** across multiple global regions.  
It includes attributes such as:

- `Model`
- `Year`
- `Region`
- `Color`
- `Fuel_Type`
- `Transmission`
- `Engine_Size_L`
- `Mileage_KM`
- `Price_USD`
- `Sales_Volume`
- `Sales_Classification`

---

## Core Components

| Component | Description |
|------------|-------------|
| **Gemini (via LangChain)** | Generates accurate SQL queries from plain English questions. |
| **LangChain** | Acts as the orchestration layer between the LLM and MySQL database. |
| **Streamlit** | Provides an intuitive web interface to interact with the system. |
| **MySQL** | Stores and manages structured BMW sales data. |

---

## Project Structure

├── .env # Stores your Google API key

├── BMW_sales_data.csv # Dataset (2010–2024)

├── langchain_helper.py # Core logic: Gemini + LangChain + SQL execution

├── main.py # Streamlit app (user interface)

└── README.md # Project documentation

---

## Run the app locally
- Install all dependencies using the command on terminal: pip install -r requirements.txt

- Configure .env: Create .env file in the repository write the actual Gemini API key in the quotations below
  GOOGLE_API_KEY="gemini_api_key"

- Setup MySQL:

- Install MySQL and MySQL Workbench on local computer. Open MySQL Workbench and create a database called 'autos' using the query CREATE DATABASE autos;

- Create a table named bmw_sales with the following query
 
DROP TABLE IF EXISTS bmw_sales;

CREATE TABLE bmw_sales (
  id INT PRIMARY KEY AUTO_INCREMENT,
  Model VARCHAR(50),
  Year INT,
  Region VARCHAR(50),
  Color VARCHAR(30),
  Fuel_Type ENUM('Petrol','Diesel','Hybrid','Electric') NULL,
  Transmission ENUM('Manual','Automatic') NULL,
  Engine_Size_L DECIMAL(3,1),        
  Mileage_KM INT,
  Price_USD DECIMAL(10,0),           
  Sales_Volume INT,
  Sales_Classification ENUM('Low','High') NULL,

  -- handy indexes for common filters
  INDEX idx_year_region (Year, Region),
  INDEX idx_model (Model),
  INDEX idx_fuel (Fuel_Type)
);

- Next, import the BMW_sales_data.csv into a table  bmw_sales.
- In the langchain_helper.py, put your own credentials:
db_user = "root"
db_password = "your_mysql_password"
db_host = "localhost"
db_name = "autos"

- Run the Streamlit application: Type the following command in terminal or command prompt to start the application
- 
python -m streamlit run main.py

- Example Questions

<img width="965" height="829" alt="Image" src="https://github.com/user-attachments/assets/55f6d6f3-9420-4337-9c96-4a59740883c3" />

<img width="880" height="821" alt="image" src="https://github.com/user-attachments/assets/adfc0212-3587-4d6b-b0c9-cd49d7a6327b" />
