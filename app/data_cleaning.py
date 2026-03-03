import pandas as pd
import numpy as np
import logging


logging.basicConfig(level=logging.INFO)


class DataCleaner:

    def __init__(self, input_path: str):
        self.input_path = input_path
        self.df = None

    def load_data(self):
        logging.info("Loading dataset...")
        self.df = pd.read_csv(self.input_path)
        return self

    def clean_ticket_price(self):
        logging.info("Cleaning ticket price...")
        self.df["Ticket_Price_Cr"] = (
            self.df["Ticket_Price_Cr"]
            .astype(str)
            .str.replace("Cr", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip()
        )

        self.df["Ticket_Price_Cr"] = pd.to_numeric(
            self.df["Ticket_Price_Cr"],
            errors="coerce"
        )
        return self

    def handle_nulls(self):
        logging.info("Handling null values...")

        self.df["Amenity_Score"].fillna(
            self.df["Amenity_Score"].median(),
            inplace=True
        )

        self.df["Booking_Status"].fillna("Not Booked", inplace=True)
        self.df["Buyer_Comments"].fillna("No Comments", inplace=True)

        return self

    def normalize_text(self):
        logging.info("Normalizing text columns...")

        text_columns = [
            "Micro_Market",
            "Builder",
            "Configuration",
            "Sales_Channel",
            "Buyer_Type",
            "Possession_Status"
        ]

        for col in text_columns:
            if col in self.df.columns:
                self.df[col] = self.df[col].astype(str).str.strip().str.title()

        return self

    def feature_engineering(self):
        logging.info("Creating new features...")

        # Booking flag
        self.df["Booking_Flag"] = np.where(
            self.df["Booking_Status"].str.lower() == "booked",
            1,
            0
        )

        # Quarter number extraction
        self.df["Quarter_Number"] = (
            self.df["Purchase_Quarter"]
            .str.extract(r"Q(\d)")
            .astype(float)
        )

        # Price per Sqft
        if "Super_Builtup_Sqft" in self.df.columns:
            self.df["Price_per_Sqft"] = (
                (self.df["Ticket_Price_Cr"] * 10000000)
                / self.df["Super_Builtup_Sqft"]
            )

        return self

    def remove_duplicates(self):
        logging.info("Removing duplicates...")
        self.df.drop_duplicates(inplace=True)
        return self

    def save(self, output_path: str):
        logging.info("Saving cleaned dataset...")
        self.df.to_csv(output_path, index=False)
        logging.info("Cleaned file saved successfully.")

    def process(self, output_path: str):
        self.load_data() \
            .clean_ticket_price() \
            .handle_nulls() \
            .normalize_text() \
            .feature_engineering() \
            .remove_duplicates() \
            .save(output_path)