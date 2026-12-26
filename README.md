US companies, banks and other borrowers owed $1.5 trillion in commercial paper in November 2026, the most since April 2009. This dataset has what they owe, week by week since 2001, and the interest they pay, day by day since 1997.

Commercial paper is a short loan that large firms sell to investors, often to pay wages and suppliers. It runs from one day to nine months and is not secured, unless it is "asset-backed". Money market funds are among the main buyers.

## What stands out

- **The market is growing again.** In mid-December 2026 it was $1.48 trillion, 12% more than a year earlier. It fell from $2.2 trillion in July 2007 to $0.9 trillion in October 2016.
- **You can see two crises in one line.** Companies with a lower credit rating normally pay 0.2 to 0.4 points more than top-rated ones to borrow for a month. On 30 December 2008 they paid 6.15 points more, and on 16 March 2020 2.27 points more.
- **Asset-backed paper is where 2007 began.** It peaked at $1.2 trillion in August 2007. In December 2026 it was $509 billion.

## Data

- `data/amounts.csv`: billions of dollars owed, by kind of borrower, each Wednesday since January 2001.
- `data/rates.csv`: interest rates in % a year, for four kinds of borrower and five lengths of loan, each working day since January 1997.

## Caveats

- **Blank means too few deals that day** for the Federal Reserve to publish a rate. This is common for top-rated banks and for loans of 60 and 90 days.
- **Rates come from actual sales**, so a single odd deal can move one. On 3 May 2021 top-rated companies seem to pay more than weaker ones.
- **Amounts are adjusted for the season**, and not for inflation. Past weeks can be revised.
- **"Weaker" is relative.** A2/P2 is the second-best class of short-term rating, still a sound borrower.

## Source and licence

Board of Governors of the Federal Reserve System, [Commercial Paper](https://www.federalreserve.gov/releases/cp/), rates to 22 December and amounts to 16 December 2026, retrieved 26 December 2026. [Public domain](https://www.federalreserve.gov/disclaimer.htm). We chose 25 series, turned millions into billions and worked out the gap between two rates.

See also [US money market funds](https://datahub.io/core/us-money-market-funds), [US corporate bond spread](https://datahub.io/core/us-corporate-bond-spread), [the financial stress index](https://datahub.io/core/financial-stress-index) and [the Fed's interest rate](https://datahub.io/core/us-fed-funds-rate).

## Upkeep

Updated daily, Monday to Friday: a job fetches the Fed's figures and checks them before publishing. Figures quoted here and in the chart text are as of 22 December 2026.
