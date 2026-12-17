# Campaign Playbook

This playbook turns the RFM segments from `src/rfm.py` into marketing actions. The business is a UK online gift retailer whose customers are largely small shops and wholesalers (UCI Online Retail dataset, Dec 2010 to Dec 2011, revenue in GBP).

## The headline

**27% of customers (Champions) bring in 69% of revenue.** Add Loyal customers and 36% of customers drive almost 80% of revenue. The biggest single risk is the **At Risk** segment: 349 customers who used to buy often and spend well (avg £2,054 each, £717k in total) but haven't ordered for about four and a half months.

So the priorities are: **protect the Champions, win back At Risk, and grow Potential Loyalists**. Lost and Hibernating customers get the cheapest treatment.

| Segment | Customers | % of customers | % of revenue | Avg days since last order | Avg orders | Avg spend |
|---|---:|---:|---:|---:|---:|---:|
| Champions | 1,177 | 27.1 | 69.3 | 13 | 9.7 | £5,232 |
| Loyal | 373 | 8.6 | 10.3 | 49 | 5.3 | £2,454 |
| Potential Loyalist | 486 | 11.2 | 2.6 | 17 | 1.9 | £483 |
| New Customers | 72 | 1.7 | 0.1 | 18 | 1.0 | £160 |
| Needs Attention | 427 | 9.8 | 2.3 | 52 | 1.6 | £489 |
| At Risk | 349 | 8.0 | 8.1 | 136 | 4.3 | £2,054 |
| About to Sleep | 68 | 1.6 | 0.1 | 52 | 1.0 | £160 |
| Hibernating | 595 | 13.7 | 3.1 | 118 | 1.6 | £470 |
| Lost | 791 | 18.2 | 4.0 | 272 | 1.3 | £444 |

---

## Personas and campaigns

### 1. Champions: "The regular stockist"
*A gift shop owner who reorders every few weeks and knows the catalogue well.*

- **Goal:** keep them, and raise order value without discounting.
- **Campaign:** VIP programme. Early access to new seasonal ranges, a named account contact, free delivery over a threshold.
- **Channel:** email plus personal outreach for the top 100 by spend.
- **Example message:** "Your Christmas range preview is ready, two weeks before everyone else."
- **KPI:** repeat rate, average order value, churn into Loyal or At Risk.
- **Avoid:** blanket discounts. They already buy at full price.

### 2. Loyal: "The steady buyer"
*Buys a few times a quarter, solid spend, slightly less recent.*

- **Goal:** move them up to Champion.
- **Campaign:** cross-sell based on what they already buy ("shops that stock X also stock Y") and volume tiers.
- **Channel:** email, triggered on product views or after an order.
- **KPI:** order frequency, number of categories bought.

### 3. At Risk: "The fading favourite" (top priority)
*Used to order often and spend well, but has gone quiet for about 4 to 5 months.*

- **Goal:** win them back before they become Lost.
- **Campaign:** three-step win-back sequence.
  1. "We've missed you" email with new arrivals in categories they bought before.
  2. One week later: a time-limited incentive (e.g. 10% off the next order or free delivery).
  3. Two weeks later: a short survey asking why they stopped ordering, plus a call for the top spenders.
- **KPI:** reactivation rate within 60 days, revenue recovered.
- **What it's worth:** an illustrative scenario. Winning back 10% of At Risk customers (35) at their past average spend would recover about £72k, close to 1% of total revenue, from a single campaign.

### 4. Potential Loyalists and New Customers: "The promising newcomer"
*Bought recently, but only once or twice so far.*

- **Goal:** get the second and third order; that is where loyalty forms.
- **Campaign:** onboarding series. Best-sellers, how to reorder quickly, and a second-order incentive that expires in 30 days.
- **Channel:** automated email flow triggered by the first order.
- **KPI:** second-order rate, time to second order.

### 5. Needs Attention and About to Sleep: "The drifting middle"
*Average buyers whose last order was around 7 weeks ago.*

- **Goal:** a low-cost nudge before they drift further.
- **Campaign:** personalised "back in stock" and seasonal reminder emails. No discount at first; add one only if there's no response.
- **KPI:** open-to-order conversion.

### 6. Hibernating and Lost: "The one-time visitor"
*Bought once or twice, a long time ago, low spend.*

- **Goal:** recover cheaply or stop spending on them.
- **Campaign:** one reactivation email with the strongest offer of the year (e.g. January sale). Anyone who doesn't engage is suppressed from paid retargeting to save budget.
- **KPI:** reactivation rate, cost saved by suppression.

---

## Budget split (suggested)

| Priority | Segments | Share of retention budget | Why |
|---|---|---:|---|
| 1 | Champions, Loyal | 40% | Protects ~80% of revenue |
| 2 | At Risk | 30% | High past value, clearly slipping |
| 3 | Potential Loyalist, New | 20% | Cheapest growth: turning first buyers into repeat buyers |
| 4 | Everyone else | 10% | Automated, low-cost touches only |

## How to measure it

Run each campaign with a **holdout group** (10% of the segment gets no campaign) so the lift is measured against what would have happened anyway. Re-run the segmentation monthly and track how many customers move up or down a segment.

## Limitations

- One year of data from one retailer, ending in 2011. Seasonality (a big Q4 spike) affects recency scores.
- Many customers are wholesalers, so spend is higher than a typical consumer brand.
- RFM looks at past behaviour only. It doesn't include margin, product mix or marketing costs.
