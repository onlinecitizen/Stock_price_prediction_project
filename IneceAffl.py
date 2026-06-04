from nasdaq import NASDAQDataIngestor

ingestor = NASDAQDataIngestor()

# Get historical quotes - period in days
historical_data = ingestor.fetch_historical_quotes("AAF", period=365)

# Convert to DataFrame
import pandas as pd
df = pd.DataFrame.from_dict(historical_data, orient='index')

print(f"Total rows: {len(df)}")
df.to_csv("airtel_africa_nasdaq.csv")