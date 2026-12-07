# BIM Conduit Takeoff

Turn an itemized electrical conduit schedule into a quantity report by level, conduit type and nominal diameter. This is a model quantity check before preparing a material list.

```sh
python takeoff.py example.csv > quantities.csv
```

| Level | Conduit type | Diameter (mm) | Segments | Modeled length (m) |
| --- | --- | ---: | ---: | ---: |
| L1 | EMT | 25 | 2 | 8.00 |
| L1 | EMT | 32 | 1 | 2.40 |
| L2 | EMT | 25 | 1 | 5.60 |

The fictional example contains **four segments totaling 16.00 m**. A repeated element ID stops the calculation to prevent double counting.

## Prepare a schedule

Export one row per straight or curved conduit segment from a single model. Map the columns to the example header and convert lengths to metres and nominal diameters to millimetres before running. Use a dot for decimal values and UTF-8 comma-separated text. Grouped schedule rows, fittings and material allowances belong outside this input. Each segment is assigned to its exported level, including a vertical segment spanning multiple levels.

Requires Python 3.8+ and its standard library. Output is CSV on stdout. Validation failures produce a line or header diagnostic on stderr and exit code 2.
