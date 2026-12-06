import csv

COLUMN_MAPPING = {
    "species": "Species",
    "flipper_length_mm": "Flipper Length (mm)",
    "culmen_length_mm": "Culmen Length (mm)",
    "culmen_depth_mm": "Culmen Depth (mm)",
    "body_mass_g": "Body Mass (g)",
    "island": "Island",
    "sex": "Sex",
}

InputFile = "data/penguins(in).csv"
OutputFile = "data/penguins_data.csv"

def clean_data():
    clean_rows = []

    with open(InputFile, mode="r", encoding="utf-8", newline="") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            new_row = {}
            valid = True

            for new_col, old_col in COLUMN_MAPPING.items():
                val = row[old_col].strip()
                if val in ("", "NA", "."):
                    valid = False
                    break

                if new_col == "species":
                    val = val.split()[0]

                new_row[new_col] = val

            if valid:
                clean_rows.append(new_row)

    with open(OutputFile, mode = "w", encoding = "utf-8", newline = "") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=COLUMN_MAPPING.keys())
        writer.writeheader()
        writer.writerows(clean_rows)

    print(f"Data cleaning complete. {len(clean_rows)} valid pinguins written to {OutputFile}.")


if __name__ == "__main__":
    clean_data()