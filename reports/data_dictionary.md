&#x20;Data Dictionary



&#x20;01\_fund\_master.csv



&#x20;Column | Type | Description |



&#x20;amfi\_code | Integer | AMFI Scheme Code |



&#x20;fund\_house | Text | Asset Management Company |



&#x20;scheme\_name | Text | Mutual Fund Scheme Name |



&#x20;category | Text | Equity/Debt |



&#x20;sub\_category | Text | Large Cap, Mid Cap, etc. |



&#x20;risk\_category | Text | Risk Classification |



02\_nav\_history.csv



Column     | Type | Description

&#x20;

amfi\_code  | Integer| AMFI Scheme Code



date       | Date | NAV date



nav        | Float| Net Asset Value of the scheme



03\_aum\_by\_fund\_house.csv



Column     | Type | Description

&#x20;

fund\_house | Text| Asset Management Company



month      | Date | Reporting Month



aum\_core   | Float| Total Assets Under Management in crores



04\_monthly\_sip\_inflows.csv



Column     | Type | Description

&#x20;

month      | Date | Reporting Month



sip\_inflow\_crore      | Float | SIP inflow amount in crores



active\_sip\_accounts   | Integer| Number of active SIP accounts



05\_category\_inflows.csv



Column     | Type | Description

&#x20;

month      | Date | Reporting Month



category   | Text | Fund Category



inflow\_crore | Float| Net inflow in crores



06\_industry\_folio\_count.csv



Column     | Type | Description

&#x20;

month      | Date | Reporting Month



category   | Text | Fund Category



folio\_count | Integer| Number of investor folios



07\_scheme\_performance.csv



Column     | Type | Description

&#x20;

amfi\_code  | Integer | AMFI Scheme Code



scheme\_name | Text | Mutual fund scheme name



fund\_house | Text| Asset Management Company



category   | Text | Fund category



plan  | Text | Direct/Regular



return\_1yr\_pct | Float | 1-year return percentage



return\_3yr\_pct | Float | 3-year return percentage



return\_5yr\_pct | Float | 5-year return percentage



benchmark\_3yr\_pct | Float | Benchmark 3-year return



alpha | Float | Alpha performance metric



beta | Float | Beta risk metric



sharpe\_ratio | Float | Risk-adjusted return measure



sortino\_ratio | Float | Downside risk-adjusted return



std\_dev\_ann\_pct | Float | Annualized standard deviation



max\_drawdown\_pct | Float | Maximum drawdown percentage



aum\_crore | Float | Assets under management in crores



expense\_ratio\_pct | Float | Expense ratio percentage



morningstar\_rating | Integer | Morningstar rating



risk\_grade | Text | Risk grade classification



08\_investor\_transactions.csv



Column     | Type | Description



investor\_id| Integer | Unique investor identifier



transaction\_date | Date | Date of transaction



amfi\_code | Integer | AMFI Scheme Code



transaction\_type | Text | SIP, Lumpsum, or Redemption



amount\_inr | Float | Transaction amount in INR



state | Text | Investor state



city | Text | Investor city



city\_tier | Text | Tier classification of city



age\_group | Text | Investor age bracket



gender | Text | Investor gender



annual\_income\_lakh | Float | Annual income in lakhs



payment\_mode| Text | Mode of payment



kyc\_status| Text | KYC verification status



09\_portfolio\_holdings.csv



Column     | Type | Description



amfi\_code | Integer | AMFI Scheme Code



holding\_name | Text | Name of security held



sector | Text | Industry sector



weight\_pct | Float | Portfolio weight percentage



market\_value\_crore | Float | Market value in crores



10\_benchmark\_indices.csv



Column     | Type | Description



date| Date | Trading date



benchmark | Text | Benchmark index name



open | Float | Opening index value



high | Float | Highest index value



low | Float | Lowest index value



close | Float | Closing index value



volume | Integer | Trading volume









