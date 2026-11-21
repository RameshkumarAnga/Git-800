# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "jupyter",
# META     "jupyter_kernel_name": "python3.12"
# META   },
# META   "dependencies": {
# META     "warehouse": {
# META       "default_warehouse": "748b7c84-00ae-4a99-8974-fbb2ac4758cf",
# META       "known_warehouses": [
# META         {
# META           "id": "748b7c84-00ae-4a99-8974-fbb2ac4758cf",
# META           "type": "MountedWarehouse"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!

-- %%sql

DECLARE @jsonDocument json = '[{"Given name":"Phillip","Family name":"Burton"},
                                {"Given name":"Phillip","Middle Name":"Anne","Family name":"Burton"}]'
SELECT @jsonDocument

# METADATA ********************

# META {
# META   "language": "sql",
# META   "language_group": "sqldatawarehouse"
# META }

# CELL ********************

SELECT @@VERSION

# METADATA ********************

# META {
# META   "language": "sql",
# META   "language_group": "sqldatawarehouse"
# META }

# CELL ********************

CREATE TABLE StagingSales (
    Id INT NOT NULL,
    JsonData VARCHAR(8000) -- Use VARCHAR to store the JSON string
);

# METADATA ********************

# META {
# META   "language": "sql",
# META   "language_group": "sqldatawarehouse"
# META }

# CELL ********************

-- Insert sample JSON string
INSERT INTO StagingSales (Id, JsonData)
VALUES (1, '{"Customer": "Alice", "Details": {"Age": 30, "City": "New York"}}');

-- Parse the JSON data
SELECT 
    Id,
    JSON_VALUE(JsonData, '$.Customer') AS CustomerName,
    JSON_VALUE(JsonData, '$.Details.City') AS City
FROM StagingSales;

# METADATA ********************

# META {
# META   "language": "sql",
# META   "language_group": "sqldatawarehouse"
# META }

# CELL ********************

CREATE TABLE StagingSales (
    Id INT NOT NULL,
    JsonData VARCHAR(8000) -- Use VARCHAR to store the JSON string
);

-- Insert sample JSON string
INSERT INTO StagingSales (Id, JsonData)
VALUES (1, '{"Customer": "Alice", "Details": {"Age": 30, "City": "New York"}}');

-- Parse the JSON data
SELECT 
    Id,
    JSON_VALUE(JsonData, '$.Customer') AS CustomerName,
    JSON_VALUE(JsonData, '$.Details.City') AS City
FROM StagingSales;

SELECT *
FROM StagingSales

# METADATA ********************

# META {
# META   "language": "sql",
# META   "language_group": "sqldatawarehouse"
# META }

# CELL ********************

import requests

pixela_endpoint = "https://pixe.la/v1/users"
USERNAME = "hello"
TOKEN = "jfld1sjfs2lkjflsj2kj5j"

user_params = {
    "token":TOKEN,
    "username":USERNAME,
    "agreeTermsOfService":"yes",
    "notMinor":"yes",
    # "thanksCode":
}

# response = requests.get(url=pixela_endpoint,json=user_params)
response = requests.post(url=pixela_endpoint,json=user_params)
print(response.text)
# print(user_response.status_code, user_response.text)


graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id":"testgraph",
    "name":USERNAME,
    "unit":"commit",
    "type":"int",
    "color":"shibafu",
}

headers = {
    "X-USER-TOKEN": TOKEN
}



graph_config["id"] = "testgraph"
response = requests.post(
    url=graph_endpoint,
    json=graph_config,
    headers=headers
)


response = requests.post(url=graph_endpoint,json=graph_config,headers=headers)
# print(f"{response.status_code}")
print(f"{response.text}")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ### Exercise Tracking with Python and Google Sheets

# CELL ********************

import requests

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token":"thisissecret", 
    "username":"a-know", 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }


response = requests.post(url=pixela_endpoint,json=user_params )
print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import requests

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token":"thisissecret", 
    "username":"mumdhana", 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }


response = requests.post(url=pixela_endpoint,json=user_params )
print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import requests

pixela_endpoint = "https://pixe.la/v1/users"

TOKEN = "thisissecret"
USER_NAME = "kumar1"

user_params = {
    "token":TOKEN, 
    "username":USER_NAME, 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }

# response = requests.post(url=pixela_endpoint,json=user_params )

graph_endpoint = "https://pixe.la/v1/users"

graph_params = {
    # "id":"graph123",
    "id":"graph1",
    "name":"Cycling Graph",
    # "name":"kumar11",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

graph_endpoint_url = f"{graph_endpoint}/{USER_NAME}/graphs"

response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)


print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import requests

pixela_endpoint = "https://pixe.la/v1/users"

TOKEN = "thisissecret"
USER_NAME = "kumar1"

user_params = {
    "token":TOKEN, 
    "username":USER_NAME, 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }

# response = requests.post(url=pixela_endpoint,json=user_params )

graph_endpoint = "https://pixe.la/v1/users"

graph_params = {
    "id":"graph123",
    # "id":"graph1",
    # "name":"Cycling Graph",
    "name":"kumar11",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

graph_endpoint_url = f"{graph_endpoint}/{USER_NAME}/graphs"

response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)


print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ## Working as expected , cool 😎

# CELL ********************

import requests

pixela_endpoint = "https://pixe.la/v1/users"

TOKEN = "thisissecret"
USER_NAME = "kumar1"

user_params = {
    "token":TOKEN, 
    "username":USER_NAME, 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }

# response = requests.post(url=pixela_endpoint,json=user_params )

graph_endpoint = "https://pixe.la/v1/users"

graph_params = {
    # "id":"graph123",
    "id":"graph12",
    "name":"Cycling Graph1",
    # "name":"kumar11",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

graph_endpoint_url = f"{graph_endpoint}/{USER_NAME}/graphs"

response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)


print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import os
from dotenv import load_dotenv
import requests

# Load environment variables from the .env file
load_dotenv()


# Read the values
USERNAME = os.getenv("PIXELA_USERNAME")
TOKEN = os.getenv("PIXELA_TOKEN")

# Setup Pixela user parameters
pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token":TOKEN, 
    "username":USERNAME, 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }

# response = requests.post(url=pixela_endpoint,json=user_params )

graph_endpoint = "https://pixe.la/v1/users"

graph_params = {
    # "id":"graph123",
    "id":"graph1",
    "name":"Cycling Graph",
    # "name":"kumar11",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

graph_endpoint_url = f"{graph_endpoint}/{USERNAME}/graphs"

response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)


print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

%pip install python-dotenv

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

import datetime

x = datetime.datetime.now()
print(x)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

from datetime import datetime
from zoneinfo import ZoneInfo

ist_time = datetime.now(ZoneInfo("Asia/Kolkata"))
print(ist_time)

date_qty = {
    "date":ist_time,
    "quantity": "1"
}



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

date_str = (datetime.now(ZoneInfo("Asia/Kolkata")) - timedelta(days=1)).strftime("%Y%m%d")
print(date_str)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# #### Pixel was deleted

# MARKDOWN ********************

# [https://pixe.la/v1/users/kumar1/graphs/graph12.html](link-URL)

# CELL ********************

import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

date_str = (datetime.now(ZoneInfo("Asia/Kolkata")) - timedelta(days=1)).strftime("%Y%m%d")

print(date_str,"\n")

pixela_endpoint = "https://pixe.la/v1/users"

TOKEN = "thisissecret"
USER_NAME = "kumar1"

user_params = {
    "token":TOKEN, 
    "username":USER_NAME, 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }

# response = requests.post(url=pixela_endpoint,json=user_params )

graph_endpoint = "https://pixe.la/v1/users"

graph_params = {
    # "id":"graph123",
    "id":"graph12",
    "name":"Cycling Graph1",
    # "name":"kumar11",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

graph_endpoint_url = f"{graph_endpoint}/{USER_NAME}/graphs"

# response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)
# response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)



# pixel_creation_endpoint = f"/v1/users/{USER_NAME}/graphs/{graph_params['id']}"
pixel_creation_endpoint = f"{pixela_endpoint}/{USER_NAME}/graphs/{graph_params['id']}/{date_str}"

# print(pixel_creation_endpoint)

pixel_data = {
    # "date" : date_str,
    "quantity" : "5.74"
}

response = requests.delete(url=pixel_creation_endpoint,json=pixel_data, headers=headers)

print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# MARKDOWN ********************

# ### Pixel Qty posted

# MARKDOWN ********************

# [https://pixe.la/v1/users/kumar1/graphs/graph12.html](link-URL)

# CELL ********************

import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

date_str = (datetime.now(ZoneInfo("Asia/Kolkata")) - timedelta(days=1)).strftime("%Y%m%d")

print(date_str,"\n")

pixela_endpoint = "https://pixe.la/v1/users"

TOKEN = "thisissecret"
USER_NAME = "kumar1"

user_params = {
    "token":TOKEN, 
    "username":USER_NAME, 
    "agreeTermsOfService":"yes", 
    "notMinor":"yes", 
    "thanksCode":"ThisIsThanksCode"
    }

# response = requests.post(url=pixela_endpoint,json=user_params )

graph_endpoint = "https://pixe.la/v1/users"

graph_params = {
    # "id":"graph123",
    "id":"graph12",
    "name":"Cycling Graph1",
    # "name":"kumar11",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

graph_endpoint_url = f"{graph_endpoint}/{USER_NAME}/graphs"

# response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)
# response = requests.post(url=graph_endpoint_url,json=graph_params , headers=headers)



# pixel_creation_endpoint = f"/v1/users/{USER_NAME}/graphs/{graph_params['id']}"
pixel_creation_endpoint = f"{pixela_endpoint}/{USER_NAME}/graphs/{graph_params['id']}"

# print(pixel_creation_endpoint)

pixel_data = {
    "date" : date_str,
    "quantity" : "9.74"
}

response = requests.post(url=pixel_creation_endpoint,json=pixel_data, headers=headers)

print(f"{response.status_code}")
print(f"{response.text}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }
