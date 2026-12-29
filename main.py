import pandas as pd
import json
import logging
import os

# Create folders
os.makedirs("output", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Logging configuration
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def data_processing():

    try:
        # Read configuration
        with open("config.json", "r") as file:
            config = json.load(file)

        logging.info("Pipeline started")

        # Read CSV file
        df = pd.read_csv(config["input_file"])
        logging.info("Input data loaded successfully")

        # Remove duplicate records
        df.drop_duplicates(inplace=True)

        # Clean missing values
        df["name"] = df["name"].fillna("Unknown")
        df["age"] = df["age"].fillna(
            config["missing_age_value"]
        )
        df["mark"] = df["mark"].fillna(
            config["missing_mark_value"]
        )
        df["department"] = df["department"].fillna("Unknown")

        # Type conversion
        df["age"] = pd.to_numeric(
            df["age"], errors="coerce"
        ).fillna(config["missing_age_value"]).astype(int)

        df["mark"] = pd.to_numeric(
            df["mark"], errors="coerce"
        ).fillna(config["missing_mark_value"])

        # Validate marks
        df["mark"] = df["mark"].clip(0, 100)

        # Transform names
        df["name"] = df["name"].astype(str).str.strip().str.title()

        # Save processed data
        df.to_csv(config["output_file"], index=False)

        logging.info("Data cleaning completed")
        logging.info("Output file created successfully")

        print("Data Processing Completed Successfully!")
        print("\nProcessed Data:")
        print(df)

    except FileNotFoundError:
        logging.error("Input or configuration file not found")
        print("Error: Required file not found")

    except Exception as e:
        logging.exception("Pipeline failed")
        print("Error:", e)


if __name__ == "__main__":
    data_processing()