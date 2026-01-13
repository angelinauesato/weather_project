# weather_project
It is a DE and DA project with weather data

I use here:
**Python** code to connect with the API from [WeatherStack](https://weatherstack.com/), which will also save the raw data in the **PostgreSQL** database.


**PostgreSQL**: 
It will have 3 main databases: 
* **airflow**: for Airflow application;
* **lightdash_db**: for the BI Tool;
* **db**: for the weather project.

  
  <img width="236" height="171" alt="Screenshot 2026-01-12 at 11 53 20 PM" src="https://github.com/user-attachments/assets/787de429-584d-4ba5-99da-c81f4c24b5b6" />

  The organization of the data for the weather project will be organized in 2 schemas:
    * **db**: to save raw data
    * **dev**: to save cleaned and transformed data


      <img width="351" height="263" alt="Screenshot 2026-01-12 at 11 59 04 PM" src="https://github.com/user-attachments/assets/3f1bb967-a38d-4c3f-8449-95396feeb9f2" />


**Airflow** will orchestrate this Python code to extract the data every 7 hours, as WeatherStack has a limit for free accounts. It will orchestrate the **DBT** run after the Python, to run the transformation of the data and prepare it for the mart layer.

### Airflow workflow:
<img width="537" height="163" alt="Screenshot 2026-01-12 at 11 46 20 PM" src="https://github.com/user-attachments/assets/aaeb9590-1e6c-4ceb-8bfa-637ead4a585f" />

**DBT**
The transformation part of the data will be diveded in 2 parts here. First, the staging layer (view) will read from raw, clean data and transform it into a certain requisite. Second the mart layer (table) that organizes the data for the BI tool.

**Lightdash**
The BI Tool is [Lightdash](https://www.lightdash.com/about).

<img width="393" height="262" alt="Screenshot 2026-01-13 at 12 02 37 AM" src="https://github.com/user-attachments/assets/43aa1a81-8afc-4cce-9129-7f35cd74bce4" />

Developed 2 mart tables as examples.

<img width="1887" height="886" alt="Screenshot 2026-01-13 at 12 05 32 AM" src="https://github.com/user-attachments/assets/9db091e4-955b-4c7f-858d-65eca518d1e2" />

