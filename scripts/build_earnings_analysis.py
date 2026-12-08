"""Rebuild the real earnings series and earnings gaps from the three input CSVs."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path


def read_rows(directory, filename):
    with (directory / filename).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def write_rows(directory, filename, columns, rows):
    with (directory / filename).open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(rows)


def build_analysis(inputs, outputs):
    salaries = read_rows(inputs, "ba_median_earnings_de_2021_2025.csv")
    prices = read_rows(inputs, "destatis_cpi_de_2021_2025.csv")
    states = read_rows(inputs, "ba_median_earnings_by_state_de_2021_2025.csv")

    nominal = {
        (row["region_code"], row["report_year"], row["occupation_aggregate"]):
        int(row["median_gross_monthly_eur"]) for row in salaries
    }
    cpi = {
        (row["region_code"], row["report_year"]): Decimal(row["cpi_annual_average"])
        for row in prices
    }
    base_years = {row["cpi_base_year"] for row in prices}
    state_keys = {(row["region_code"], row["report_year"], row["state_code"]) for row in states}
    if len(nominal) != len(salaries) or len(cpi) != len(prices) or len(state_keys) != len(states):
        raise ValueError("Duplicate input keys")
    if len(base_years) != 1 or any(value <= 0 for value in cpi.values()):
        raise ValueError("Expected positive CPI values with a common base year")

    cpi_base_year, = base_years
    real_rows = []
    gap_rows = []
    state_rows = []
    for (region, year, group), earnings in nominal.items():
        current_cpi = cpi[region, year]
        reference_cpi = cpi[region, "2021"]
        real = earnings * reference_cpi / current_cpi
        real_rows.append((year, region, group, earnings, current_cpi, cpi_base_year,
                          2021, reference_cpi, f"{real:.2f}"))
        if group == "Insgesamt":
            ikt = nominal[region, year, "43"]
            gap = ikt - earnings
            gap_rows.append((year, region, earnings, ikt, gap, f"{Decimal(gap) * 100 / earnings:.2f}"))

    for row in states:
        region, year = row["region_code"], row["report_year"]
        earnings = int(row["median_gross_monthly_eur"])
        overall = nominal[region, year, "Insgesamt"]
        gap = earnings - overall
        state_rows.append((year, region, row["state_code"], row["state_name"], earnings,
                           overall, gap, f"{Decimal(gap) * 100 / overall:.2f}"))

    outputs.mkdir(parents=True, exist_ok=True)
    write_rows(outputs, "ba_real_median_earnings_de_2021_2025.csv",
               "report_year region_code occupation_aggregate median_gross_monthly_eur "
               "cpi_annual_average cpi_base_year price_base_year price_base_cpi real_median_gross_monthly_eur",
               real_rows)
    write_rows(outputs, "ba_median_earnings_gap_de_2021_2025.csv",
               "report_year region_code overall_median_eur kldb43_median_eur earnings_gap_eur earnings_gap_pct",
               gap_rows)
    write_rows(outputs, "ba_state_earnings_gap_de_2021_2025.csv",
               "report_year region_code state_code state_name state_median_gross_monthly_eur "
               "national_median_gross_monthly_eur earnings_gap_eur earnings_gap_pct",
               state_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    build_analysis(args.input_dir, args.output_dir)
