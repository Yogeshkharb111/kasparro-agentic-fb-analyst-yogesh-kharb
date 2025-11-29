# Data Schema & Instructions

## Dataset

### File: `synthetic_fb_ads_undergarments.csv`

**Size**: ~1000 rows (sample dataset for quick testing and reproducibility)

**Source**: Synthetically generated Facebook Ads performance data for undergarment product campaigns.

---

## Schema

The CSV contains the following columns:

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| `campaign_name` | string | Unique campaign identifier | `"men bold colors drop"` |
| `spend` | float | Ad spend in USD | `125.50` |
| `impressions` | int | Number of times ad was shown | `45000` |
| `clicks` | int | Number of ad clicks | `467` |
| `roas` | float | Return on ad spend | `9.8` |
| `ctr` | float | Click-through rate (clicks / impressions) | `0.0104` |
| `platform` | string | Ad platform: 'Facebook' or 'Instagram' | `"Facebook"` |
| `country` | string | 2-letter country code | `"US"` |
| `creative_message` | string | Ad copy / creative message | `"Wire-free ease, cloud-soft cups — try our vests!"` |

---

## Data Characteristics

- **Campaigns**: 20+ distinct campaign names
- **Platforms**: Facebook and Instagram
- **Countries**: US, UK, CA, AU, DE (representing major markets)
- **Date Range**: Synthetic data (no date column; treated as snapshot)
- **CTR Range**: 0.0080–0.0160 (typical for direct response ads)
- **ROAS Range**: 8.5–12.0 (healthy ecommerce benchmarks)

---

## Using Your Own Data

### Minimum Required Columns

To use your own dataset, include at least these columns:

```csv
campaign_name,spend,impressions,clicks,roas,ctr,platform,country,creative_message
```

### Steps

1. **Prepare CSV**: Ensure all columns are present with correct names.
2. **Place in `data/` folder**: e.g., `data/my_data.csv`
3. **Update config**: Edit `config/config.yaml`:
   ```yaml
   data_path: "data/my_data.csv"
   ```
4. **Run analysis**:
   ```powershell
   py -3.11 run.py "Analyze ROAS drop"
   ```

### Data Quality Notes

- **Missing values**: The system handles NaN but warns. Fill or drop rows with missing critical fields.
- **Duplicates**: Campaign names should be unique per row (campaigns can appear multiple times in time-series data).
- **Data types**: Numeric fields (spend, impressions, clicks, ctr, roas) must be convertible to float.
- **Normalization**: CTR should be in range [0, 1]; ROAS typically [0, 20].

---

## Sample Output

When you run analysis on the sample data, you get:

- **5 hypotheses** explaining ROAS variance
- **8 creative recommendations** for low-CTR campaigns
- **Evidence** for each hypothesis (correlation coefficients, platform stats, etc.)
- **JSON + Markdown** outputs for programmatic and human consumption

See `README.md` for example outputs.

---

## Future Enhancements

- Add timestamp column for time-series analysis
- Include A/B test labels for causal inference
- Support multi-currency datasets
- Stream updates (current: batch only)
