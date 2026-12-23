The world's supply chains are under more strain than usual again. The New York Fed's index of supply chain pressure reached 1.8 in April 2026, its highest since July 2022. It has eased since, to 1.1 in November.

The index combines 27 figures on shipping costs, air freight prices and factory delays into one number a month, from January 1998. Zero is average pressure. The unit is standard deviations, a measure of how far a month is from usual: before 2020, only one month was above 1.

Updated monthly. The Federal Reserve Bank of New York publishes a new figure on about the fourth working day of each month.

## What stands out

- **2026 is the most strained year outside the pandemic.** It has averaged 1.1 so far. The only years with more were 2020 (1.6), 2021 (3.0) and 2022 (2.2). The next highest is 2018, at 0.4.
- **The record is 4.4, in December 2021.** Two years earlier it was at its average, zero.
- **Pressure jumped in one month.** It went from 0.6 in March 2026 to 1.8 in April.
- **The highest month before the pandemic was April 2011,** at 1.6. The Fed links the rise that year to the earthquake and tsunami in Japan and floods in Thailand.
- **First readings can be far out.** The figure for October 2023 was first published as −1.7, the lowest in the whole series at the time. It is now −0.4. Most months change by less than 0.1.

## Data

- `data/monthly.csv` has the index for each month, and the first figure the Fed published for it, since December 2021.
- `data/yearly.csv` has the average, highest and lowest month of each year.

## Caveats

- **It measures strain, not its cause.** The Fed tries to strip out changes in demand, so that a boom in orders doesn't look like a supply problem, but says this isn't perfect.
- **Recent months get revised,** usually up to a year back, as late figures replace estimates.
- **Coverage is thinner in early years.** Factory surveys start in 2001 for Japan and 2004 for China, South Korea and Taiwan. The Fed's method fills the gaps with estimates.
- **The factory figures cover seven economies:** China, the euro area, Japan, South Korea, Taiwan, the United Kingdom and the United States.
- **It isn't an official estimate.** The Fed says the index doesn't represent official estimates of the New York Fed, its president, the Federal Reserve System or the Federal Open Market Committee.

## Source and licence

Source: Federal Reserve Bank of New York, Global Supply Chain Pressure Index, https://www.newyorkfed.org/research/policy/gscpi, retrieved 23 December 2026. The method is in [a post by its economists](https://libertystreeteconomics.newyorkfed.org/2022/01/a-new-barometer-of-global-supply-chain-pressures/) and their [staff report](https://www.newyorkfed.org/research/staff_reports/sr1017).

© 2026 Federal Reserve Bank of New York. Content from the New York Fed subject to the [Terms of Use](https://www.newyorkfed.org/privacy/termsofuse) at newyorkfed.org. They let you use, copy and share the figures for personal or business purposes, if you credit the New York Fed, label any changes and pass on the same terms. The monthly figures are unchanged. DataHub added the yearly averages and picked out the first readings. The New York Fed doesn't endorse this version.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/supply-chain-pressure-index/blob/main/.github/workflows/update.yml) downloads both of the Fed's files on the 9th of each month. The build stops if a month is missing or the two files disagree.
