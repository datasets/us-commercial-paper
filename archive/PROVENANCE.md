# Provenance

`frb-commercial-paper.csv.gz` (sha256 e111248b3145e02c53b00518d2a68144378c0e3a8f857a1f748a404e07ec4e6b): 25 series from the Federal Reserve Board's Commercial Paper release, taken from the full file https://www.federalreserve.gov/releases/cp/data/FRB_cp_xml.zip: 20 daily rates (% a year) and 5 weekly amounts (million dollars, seasonally adjusted), as published. Days without a figure (-9999 in the source) have no row. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence: work of the US government. https://www.federalreserve.gov/disclaimer.htm: information on the site is in the public domain unless otherwise noted, and credit is requested.

Changes made: columns given plain names, amounts turned into billions, one column added (the gap between two rates). No figure altered.
