# Customer Segmentation & Campaign Playbook

**Business question:** an online retailer has 4,300+ customers and one retention budget. Who should it spend it on, and what should it say to them?

**Answer in one line:** 27% of customers bring in 69% of revenue, and 349 previously valuable customers (£717k in past revenue) are quietly slipping away. Protect the first group, win back the second.

![Customer share vs revenue share by segment](outputs/segment_share.png)

## What I did

1. **Cleaned** 541,909 real transactions from a UK online retailer (UCI Online Retail dataset) down to 392,692 valid purchases: removed cancellations, returns, missing customers and duplicates.
2. **Scored every customer** on RFM: **R**ecency (days since last order), **F**requency (number of orders) and **M**onetary (total spend), each on a 1 to 5 scale.
3. **Grouped them into 9 segments** such as Champions, At Risk and Lost, using standard RFM rules.
4. **Wrote a campaign playbook** with a persona, campaign, channel, KPI and budget share for each segment: see **[PLAYBOOK.md](PLAYBOOK.md)**.

## Key findings

| Segment | % of customers | % of revenue | What to do |
|---|---:|---:|---|
| Champions | 27% | 69% | VIP programme, early access, no blanket discounts |
| Loyal | 9% | 10% | Cross-sell to move them up to Champion |
| At Risk | 8% | 8% | **Top priority:** three-step win-back sequence |
| Potential Loyalist + New | 13% | 3% | Onboarding flow to get the second order |
| Hibernating + Lost | 32% | 7% | One cheap reactivation try, then stop paying to retarget |

- Winning back just 10% of At Risk customers at their past spend would recover about **£72k** (illustrative).
- Almost a third of customers (Hibernating and Lost) bring in only 7% of revenue. Moving budget away from them funds the win-back campaign.

![Customers by RFM score](outputs/rfm_heatmap.png)

## Run it yourself

```bash
pip install -r requirements.txt
python src/rfm.py
```

The script downloads the dataset on first run and writes to `outputs/`:

- `customer_segments.csv`: every customer with their R, F, M scores and segment
- `segment_summary.csv`: segment-level totals
- `segment_share.png`, `rfm_heatmap.png`: the charts above

## Tools

Python, pandas, matplotlib.

## Data

Daqing Chen, *Online Retail* dataset, UCI Machine Learning Repository (2015). https://doi.org/10.24432/C5BW33. Licensed CC BY 4.0.
