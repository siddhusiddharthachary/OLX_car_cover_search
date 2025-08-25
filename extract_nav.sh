#!/bin/bash

# Download NAVAll.txt file
curl -s "https://www.amfiindia.com/spages/NAVAll.txt" -o NAVAll.txt

# Extract Scheme Name and Asset Value (Net Asset Value)
# Skip header lines until the data starts, then cut required fields
grep -v '^#' NAVAll.txt | awk -F ';' 'NF > 4 {print $4 "\t" $5}' > scheme_nav.tsv

echo "Extraction complete. Data saved in scheme_nav.tsv"
