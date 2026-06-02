import time
from datetime import datetime
import requests
import random
from sodapy import Socrata
from requests.exceptions import RequestException

def get_data(
    dataset_id, endpoint,
    datetime_field=None, start_date=None, end_date=None, order=None,
    first_filter_field=None, first_filter_value=None, 
    second_filter_field=None, second_filter_value=None, 
    third_filter_field=None, third_filter_value=None,
    app_token="kjq2CVUY8KuvJyRpYHcQ5dfwj", base_sleep=5, limit=100000, max_retries=3, backoff_factor=2,
):

    client = Socrata(endpoint, app_token=app_token)
    all_data = []
    offset = 0
    page = 0

    # Setting up conditions to zero in on the data
    where_clauses = []

    if first_filter_field and first_filter_value is not None:
        safe_val1 = str(first_filter_value).replace("'", "''")
        where_clauses.append(f"{first_filter_field} = '{safe_val1}'")
    if second_filter_field and second_filter_value is not None:
        safe_val2 = str(second_filter_value).replace("'", "''")
        where_clauses.append(f"{second_filter_field} = '{safe_val2}'")
    if third_filter_field and third_filter_value is not None:
        safe_val3 = str(third_filter_value).replace("'", "''")
        where_clauses.append(f"{third_filter_field} = '{safe_val3}'")        

    if start_date and end_date:
        where_clauses.append(f"{datetime_field} BETWEEN '{start_date}' AND '{end_date}'")
    elif start_date:
        where_clauses.append(f"{datetime_field} >= '{start_date}'")
    elif end_date:
        where_clauses.append(f"{datetime_field} <= '{end_date}'")

    where = " AND ".join(where_clauses) if where_clauses else None

    # Pagination loop
    while True:
        retries = 0
        while retries < max_retries:
            try:
                print(f"Getting page {page + 1} with offset {offset}...")
                response = client.get(
                    dataset_id,
                    limit=limit,
                    order=order,
                    offset=offset,
                    where=where,
                )
                break
            except RequestException as e:
                retries += 1
                wait_time = base_sleep * (backoff_factor ** (retries - 1))
                print(f"[Retry {retries}/{max_retries}] {e}")
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
        else:
            raise RuntimeError(f"Reached {max_retries} attempts. Failed to get data.")

        if not response:
            print("Finished getting all data.")
            break

        all_data.extend(response)
        fetched_count = len(response)
        offset += fetched_count
        page += 1

        print(f"Obtained page {page}, records in this page: {fetched_count}, total records: {len(all_data)}")

        if fetched_count < limit:
            print("All data obtained.")
            break

        sleep_time = random.randint(base_sleep, base_sleep * 2)
        print(f"Sleeping for {sleep_time} seconds...")
        time.sleep(sleep_time)

    print("Finished fetching all data!")
    return all_data

if __name__ == "__main__":
    endpoint = input("Enter Socrata endpoint url: ")
    dataset_id = input("Enter dataset id: ")
    datetime_field = input("Enter datetime field: ") or None
    start_date = input("Enter start date YYYY-MM-DD): ") or None
    end_date = input("Enter end date YYYY-MM-DD): ") or None
    first_filter_field = input("Enter first filter field: ") or None
    first_filter_value = input("Enter first filter value: ") or None
    second_filter_field = input("Enter second filter field: ") or None
    second_filter_value = input("Enter second filter value: ") or None
    app_token = input("Enter app token: ") or None

    data = get_data(
        dataset_id=dataset_id,
        endpoint=endpoint,
        datetime_field=datetime_field,
        start_date=start_date,
        end_date=end_date,
        first_filter_field=first_filter_field,
        first_filter_value=first_filter_value,
        second_filter_field=second_filter_field,
        second_filter_value=second_filter_value,
        app_token=app_token,
    )

    print(f"Total records fetched: {len(data)}")