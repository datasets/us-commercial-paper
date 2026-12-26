Commercial paper is how large firms and banks borrow for a short time, from one day to nine months. When trust in borrowers goes, this market shows it first in the price. On 30 December 2008 companies with weaker credit ratings paid 6.15 points more than strong ones to borrow for a month. In December 2026 they paid 0.3 points more. This dataset has those rates for each working day since 1997, and what borrowers owe each week since 2001.

The loans are sold to investors and are not secured, unless they are "asset-backed".

## What stands out

- **Two crises stand out in one line.** The gap between weaker and stronger companies is usually about a quarter of a point. It averaged almost 5 points in December 2008, and reached 2.27 points on 16 March 2020.
- **The market is still a third smaller than in 2007.** Borrowers in the US market owed $1.48 trillion in mid-December 2026, against $2.22 trillion in July 2007. The low was $0.9 trillion in October 2016.
- **Asset-backed paper shrank most.** It peaked at $1.2 trillion in August 2007 and was $509 billion in December 2026.

## Data

- `data/amounts.csv`: billions of dollars owed, by kind of borrower, each Wednesday since January 2001.
- `data/rates.csv`: interest rates in % a year, for four kinds of borrower and five lengths of loan, each working day since January 1997.

## Caveats

- **Blank means too few deals that day** for the Federal Reserve to publish a rate. This is common for top-rated banks and for loans of 60 and 90 days. Some rates start only in 1998, and asset-backed ones in 2001.
- **Rates are the Fed's estimates**, worked out from the day's sales. A few odd deals can move one: on 3 May 2021 top-rated companies seem to pay more than weaker ones.
- **Amounts are adjusted for the season**, and the adjustment matters. Adjusted, the total rose 12% in the year to mid-December 2026. Unadjusted, it rose 2%. Both totals are in the file. Neither is adjusted for inflation.
- **Borrowers are not all American.** Firms and banks from abroad borrow here too.
- **"Weaker" is relative.** A2/P2 is the second-best class of short-term rating, still a sound borrower.

## Source and licence

Board of Governors of the Federal Reserve System, [Commercial Paper](https://www.federalreserve.gov/releases/cp/), worked out from data supplied by The Depository Trust & Clearing Corporation (DTCC). Rates to 22 December and amounts to 16 December 2026, retrieved 26 December 2026. [Public domain](https://www.federalreserve.gov/disclaimer.htm). We chose 26 series, turned millions into billions and worked out the gap between two rates.

See also [US money market funds](https://datahub.io/core/us-money-market-funds), [US corporate bond spread](https://datahub.io/core/us-corporate-bond-spread), [the financial stress index](https://datahub.io/core/financial-stress-index) and [the Fed's interest rate](https://datahub.io/core/us-fed-funds-rate).

## Upkeep

Updated daily, Monday to Friday: a job fetches the Fed's figures and checks them before publishing. Figures quoted here and in the chart text are as of 22 December 2026.
