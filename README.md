# get_opendata

## About this project
A simple query builder to retrurn data from the <a href='https://www.opendatanetwork.com/search?q='>Open Data framework</a>, which is used by numerous US local and state government (such as <a href='https://opendata.cityofnewyork.us/'>New York City</a>,  <a href='https://data.ny.gov/'>New York State</a> and <a href='https://data.cityofchicago.org/'>Chicago</a>) to host civic data.

## Getting Started
### Requirement 
Having access tokens helps speed up the process but are not necessary in most cases.

### Installing the module
 ````bash
pip install git+https://github.com/kcinbk/get_opendata.git
````

### Running it in Jupyternotebook
````python
from get_opendata import get_data 
````
### Exmaple: Querying the <a href='https://data.cityofnewyork.us/City-Government/Citywide-Payroll-Data-Fiscal-Year-/k397-673e/'>payroll records</a> of the Department of Social Services of New York City between Fiscal Year 2014 and Fiscal Year 2025. 
````python
data = get_data(endpoint = 'data.cityofnewyork.us', 
                dataset_id = 'k397-673e',
                datetime_field= 'fiscal_year',
                start_date = '2014', 
                end_date = '2025',
                first_filter_field = 'agency_name',
                first_filter_value= 'HRA/DEPT OF SOCIAL SERVICES'
                )
````

## Contact the author
<a href="https://kcinbk.github.io">Keenan Chen</a>.




