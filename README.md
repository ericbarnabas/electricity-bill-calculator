# Electricity Bill Calculator

A command-line Python application that calculates electricity bills using Nigerian NERC tariff bands.

## Features
- Calculates bills for tariff bands A through E
- Applies 7.5% VAT and fixed charges automatically
- Generates a formatted receipt for each customer
- Saves all billing records persistently to a JSON file
- View all billing history and tariff band rates

## How to Run
python bill.py

## NERC Tariff Bands
- Band A: N225.00/kWh
- Band B: N68.49/kWh
- Band C: N62.33/kWh
- Band D: N56.18/kWh
- Band E: N50.12/kWh

## Concepts Demonstrated
- Object Oriented Programming (Classes, Class variables, Methods)
- Dictionary data structures for tariff lookup
- Date and time handling with datetime module
- File I/O and data persistence with JSON
- Input validation with try/except