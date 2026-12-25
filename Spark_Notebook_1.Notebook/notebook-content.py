# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "a72d013d-6b90-48fb-a373-de0d98286dec",
# META       "default_lakehouse_name": "practice_lh",
# META       "default_lakehouse_workspace_id": "b61f1fb3-db93-481e-a308-cb99db714dc0",
# META       "known_lakehouses": [
# META         {
# META           "id": "a72d013d-6b90-48fb-a373-de0d98286dec"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# ## **Spark Practise**

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!

df = spark.createDataFrame(
    [("Bob", 13, 40.3, 150.5), ("Alice", 12, 37.8, 142.3), ("Tom", 11, 44.1, 142.2)],
    ["name", "age", "weight", "height"],
)

df.describe(['age']).show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

lap_df = (
    spark.read
    .option("header", "true")          # use first row as column names
    .option("inferSchema", "true")     # infer int/double/string types
    .option("pathGlobFilter", "*.csv") # skips .DS_Store
    .load("Files/raw/lap_times/")
)

lap_df.printSchema()
lap_df.show(10)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

folder_path = "Files/raw/lap_times/"

# List all items in the folder
files = notebookutils.fs.ls(folder_path)

# Filter and print only CSV files
csv_files = [f.path for f in files if f.name.endswith(".csv")]
for path in csv_files:
    print(path)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

lap_df = (
    spark.read
    .option("header", "true")          # use first row as column names
    .option("inferSchema", "true")     # infer numeric/string types
    .csv(csv_files)                    # uses the list you printed above
)

lap_df.printSchema()
lap_df.show(10, truncate=False)
print("Total rows:", lap_df.count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.format("csv").option("header","true").load("Files/raw/lap_times/lap_times_split_1.csv")
# df now is a Spark DataFrame containing CSV data from "Files/raw/lap_times/lap_times_split_1.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

circuits_df = spark.read.format("csv").option("header","true").load("Files/raw/circuits.csv")
# df now is a Spark DataFrame containing CSV data from "Files/raw/lap_times/lap_times_split_1.csv".

display(circuits_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

circuits_df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

circuits_df.describe().show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# - **Ingest All 8 files into the data lake**
# 
# - **Ingested data must have the schema applied**
# 
# - **Ingested data must have audit columns**
# 
# - **Ingested data must be stored in columnar format (i.e., Parquet)**
# 
# - **Must be able to analyze the ingested data via SQL**
# 
# - **Ingestion logic must be able to handle incremental load**

# CELL ********************

circuits_df.show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

circuits_df = spark.read.format("csv") \
.option("header","true") \
.option("inferSchema","true") \
.load("Files/raw/circuits.csv")
# df now is a Spark DataFrame containing CSV data from "Files/raw/lap_times/lap_times_split_1.csv".

display(circuits_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
