# Module 6 Reflection

During this assignment, I created an ETL pipeline that
combined inventory data from a REST JSON API and order
data from a SOAP XML API. I transformed the SKU IDs
from integers into strings and added the SPTBG- prefix
before storing the records in a unified SQLite database.

One challenge was getting the APIs to communicate
properly and making sure the different data formats
were consistent. My code evolved to include duplicate
prevention, automated scheduling, and a unified API
for retrieving transformed records.

After running the curl test, I successfully retrieved
400 records. The sample inventory SKU was SPTBG-1,
and the sample order SKU was SPTBG-35. The validation
returned True, confirming that all retrieved SKU IDs
were strings with the required prefix.

This assignment helped me better understand data
transformation, API interoperability, and the importance
of testing. I would like to learn more about automated
testing and handling larger amounts of data efficiently.
